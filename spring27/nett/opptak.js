// Vis opptakene fra Brick Studio på prosjektsiden, og legg dem klare til Python.
(() => {
  "use strict";
  const side = sti => sti.replace(/\.html$/, "");
  const lager = (modus, arbeid) => new Promise((ferdig, feil) => {
    const apning = indexedDB.open("brick-studio-recordings", 1);
    apning.onupgradeneeded = () => apning.result.createObjectStore("recordings", {keyPath: ["project", "name"]});
    apning.onerror = () => feil(apning.error);
    apning.onsuccess = () => {
      const db = apning.result, endring = db.transaction("recordings", modus);
      const svar = arbeid(endring.objectStore("recordings"));
      endring.oncomplete = () => { db.close(); ferdig(svar.result); };
      endring.onabort = () => { db.close(); feil(endring.error); };
    };
  });
  const lag = (type, tekst, klikk) => {
    const element = document.createElement(type);
    if (tekst) element.textContent = tekst;
    if (klikk) element.onclick = klikk;
    return element;
  };
  const filnavn = opptak => opptak.name + ".csv";
  const hent = async () => (await lager("readonly", hylle => hylle.getAll()))
    .filter(opptak => side(opptak.project) === side(location.pathname))
    .sort((a, b) => a.name.localeCompare(b.name, "nb", {numeric: true}));

  // Legg de samme filene i arbeidsmappa til Python. Kall ett om gangen.
  let ko = Promise.resolve(), lagt = new Set(), sist = "[]";
  const klargjor = alle => ko = ko.catch(() => {}).then(async () => {
    const naa = JSON.stringify(alle.map(({name, saved}) => [name, saved]));
    if (!globalThis.qpyodideStartupPhaseDone || naa === sist) return;
    const regler = globalThis.qpyodideCellDetails.map(celle => celle.options?.files).find(Boolean);
    const python = await globalThis.qpyodideReady;
    const gamle = (await python.transferFiles("list", regler)).files.filter(({name}) => lagt.has(name));
    if (gamle.length) await python.transferFiles("delete", regler, gamle);
    if (alle.length) {
      const svar = await python.transferFiles("import", regler, alle.map(opptak => new File([opptak.source], filnavn(opptak))));
      if (svar.error) throw Error(svar.error);
    }
    lagt = new Set(alle.map(filnavn));
    sist = naa;
  });

  function boks(rot) {
    const tittel = lag("p"), liste = lag("ul"), melding = lag("p");
    tittel.append(lag("strong", "Opptak fra Brick Studio"));
    melding.setAttribute("role", "status");
    const velger = lag("input");
    Object.assign(velger, {type: "file", accept: ".csv", multiple: true, hidden: true});
    velger.onchange = async () => {
      try {
        const eksisterende = new Map((await hent()).map(rad => [rad.name, rad]));
        for (const fil of velger.files) {
          const name = fil.name.replace(/\.csv$/i, "");
          if (!/^[A-Za-z0-9_-]{1,40}$/.test(name) || !/\.csv$/i.test(fil.name)) {
            melding.textContent = "Bruk opptaksnavnet fra oppgaven og endelsen .csv. Sjekk " + fil.name;
            return;
          }
          const gammel = eksisterende.get(name);
          const source = await fil.text();
          if (gammel && gammel.source !== source && !confirm(`Erstatte opptaket ${name} med ${fil.name}?`)) continue;
          const rad = {project: gammel?.project ?? location.pathname, name, original: fil.name, source, saved: Date.now()};
          await lager("readwrite", hylle => hylle.put(rad));
          eksisterende.set(name, rad);
          await vis();
        }
      } catch {
        melding.textContent = "Kunne ikke hente opptaket. Sjekk fila og lagringsplassen i nettleseren.";
      } finally {
        velger.value = "";
      }
    };
    const fra = lag("button", "Hent en CSV-fil fra datamaskinen", () => velger.click());
    fra.type = "button";
    async function vis() {
      try {
        const alle = await hent();
        liste.replaceChildren(...alle.map(opptak => {
          const rad = lag("li"), lagre = lag("button", "Lagre kopi", () => {
            const lenke = lag("a");
            lenke.href = URL.createObjectURL(new Blob([opptak.source], {type: "text/csv"}));
            lenke.download = filnavn(opptak);
            lenke.click();
            setTimeout(() => URL.revokeObjectURL(lenke.href), 1000);
          });
          const slett = lag("button", "Slett", async () => {
            if (!confirm(`Slette opptaket ${opptak.name}?`)) return;
            await lager("readwrite", hylle => hylle.delete([opptak.project, opptak.name]));
            vis();
          });
          for (const knapp of [lagre, slett]) {
            knapp.type = "button";
            knapp.ariaLabel = `${knapp.textContent} ${opptak.name}`;
          }
          const tid = new Date(opptak.saved).toLocaleString("nb", {day: "numeric", month: "short", hour: "2-digit", minute: "2-digit"});
          rad.append(lag("code", opptak.name), ` ${tid} `, lagre, slett);
          return rad;
        }));
        melding.textContent = alle.length ? "" : "Ingen opptak ennå. De dukker opp her når dere velger Send til prosjektet i Brick Studio i denne nettleseren.";
        await klargjor(alle);
      } catch {
        melding.textContent = "Nettleseren kan ikke vise opptakene. Lagre dem som CSV i Brick Studio og last ned prosjektet til egen maskin.";
      }
    }
    rot.append(tittel, liste, melding, fra, velger);
    addEventListener("qpyodide-startup-done", () => { sist = "[]"; vis(); });
    addEventListener("focus", vis);
    document.addEventListener("visibilitychange", () => { if (!document.hidden) vis(); });
    vis();
  }
  addEventListener("DOMContentLoaded", () => document.querySelectorAll(".opptak").forEach(boks));
})();
