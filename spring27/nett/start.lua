-- Legg samme program og simulerte filer i CTMs Python-mappe ved bygging.
local root = quarto.project.directory .. "/kode/"
local function read(path)
  local f = assert(io.open(root .. path, "r"))
  local text = f:read("*a")
  f:close()
  return text
end

local function cell(text)
  return pandoc.CodeBlock(text, pandoc.Attr("", {"pyodide-python"}))
end

function Div(el)
  local id = el.attributes.prosjekt
  if not id then return end
  local program = el.attributes.program or id
  local start = cell("#| files: true\nny_runde()\n" .. read(program .. ".py"))
  -- Behold ukeankeret og nedlastingslenken under det interaktive vinduet.
  if el.classes:includes("ukekode") then
    el.content:insert(1, start)
    start = pandoc.Div(el.content, pandoc.Attr(el.identifier, el.classes))
  end
  if el.attributes.program then return start end
  local setup = {
    "#| context: setup", "import sys, pathlib, numpy, matplotlib.pyplot",
    "mappe = pathlib.Path('.prosjekt').resolve()",
    "mappe.mkdir(exist_ok=True)", "(mappe / 'raadata').mkdir(exist_ok=True)",
    "sys.path.insert(0, str(mappe))"
  }
  local function add(file)
    table.insert(setup, "(mappe / '" .. file .. "').write_text(" ..
      quarto.json.encode(read(file)) .. ", encoding='utf-8')")
  end
  local bibliotek = quarto.json.decode(read("../nett/bibliotek.json"))
  for _, modul in ipairs(bibliotek[id]) do add(modul .. ".py") end
  for _, folder in ipairs({"", "raadata/"}) do
    for _, file in ipairs(pandoc.system.list_directory(root .. folder)) do
      if file:match("^sim_" .. id .. ".*%.csv$") then add(folder .. file) end
    end
  end
  -- CTM beholder Python-variabler mellom kjøringer på samme side.
  table.insert(setup, [[
def ny_runde():
    matplotlib.pyplot.close("all")
    for navn in set(globals()) - _opprinnelig:
        if not navn.startswith("_"):
            globals().pop(navn, None)
_opprinnelig = set(globals())
]])
  return {cell(table.concat(setup, "\n")), start}
end
