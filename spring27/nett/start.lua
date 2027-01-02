-- Lag kodevinduene på prosjektsidene av de samme filene som ligger i pakkene til egen maskin.
local root = quarto.project.directory .. "/"
local studio = "https://aacchhee.github.io/brickstudio/?lang=nb&program=/ev3-teaching/robot/"
local hentet = {}
local seddel = "from maalinger import maalinger\n"

local function read(path)
  local f = io.open(root .. path, "r")
  if not f then return nil end
  local text = f:read("*a")
  f:close()
  return text
end

local function cell(text)
  return pandoc.CodeBlock(text, pandoc.Attr("", {"pyodide-python"}))
end

-- Finn modulene et program trenger, også dem modulene henter selv.
local function moduler(text, funnet)
  for navn in ("\n" .. text):gmatch("\nfrom ([%w_%.]+) import") do
    navn = navn:gsub("^verktoy%.", "")
    local kode = not funnet[navn] and read("verktoy/" .. navn .. ".py")
    if kode then
      funnet[navn] = true
      table.insert(funnet, navn .. ".py")
      moduler(kode, funnet)
    end
  end
  return funnet
end

local function klargjoring(id)
  local filer = {"__init__.py"}
  for _, uke in ipairs(pandoc.system.list_directory(root .. "uker/" .. id)) do
    if uke:match("%.py$") then moduler(read("uker/" .. id .. "/" .. uke), filer) end
  end
  for _, folder in ipairs({"", "raadata/"}) do
    for _, file in ipairs(pandoc.system.list_directory(root .. "verktoy/" .. folder)) do
      if file:match("^sim_" .. id .. ".*%.csv$") then table.insert(filer, folder .. file) end
    end
  end
  local setup = {
    "#| context: setup", "import sys, pathlib, numpy, matplotlib.pyplot",
    "_mappe = pathlib.Path('/prosjekt/verktoy')",
    "(_mappe / 'raadata').mkdir(parents=True, exist_ok=True)",
    "sys.path.insert(0, '/prosjekt')", "maalinger = None"
  }
  for _, file in ipairs(filer) do
    table.insert(setup, "(_mappe / '" .. file .. "').write_text(" ..
      quarto.json.encode(read("verktoy/" .. file)) .. ", encoding='utf-8')")
  end
  return cell(table.concat(setup, "\n"))
end

function Div(el)
  -- Denne teksten gjelder bare notatboka på egen maskin.
  if el.classes:includes("maskin") then return {} end
  if el.classes:includes("nett") then return el.content end
  local id = el.attributes.prosjekt
  if not id then return end
  local program = el.attributes.program
  local kode = read("uker/" .. id .. "/" .. program .. ".py"):gsub(seddel, "")
  local ut = {}
  if not hentet[id] then
    hentet[id] = true
    table.insert(ut, klargjoring(id))
  end
  if program == "maalinger" then
    kode = "#| autorun: true\n#| files: true\n" .. kode
    if read("robot/" .. id .. ".py") then
      table.insert(ut, pandoc.Div({}, pandoc.Attr("", {"opptak"})))
      quarto.doc.add_html_dependency({name = "opptak", scripts = {"opptak.js"}})
    end
  end
  table.insert(ut, cell(kode))
  return pandoc.Div(ut, pandoc.Attr(el.identifier, el.classes))
end

function Span(el)
  if el.classes:includes("maskin") then return {} end
  if el.classes:includes("nett") then return el.content end
end

-- Robotprogrammene åpnes rett i Brick Studio.
function Link(el)
  local program = el.target:match("^[%./]*robot/([%w_]+%.py)$")
  if program then
    el.target = studio .. program
  end
  if el.target:match("^https://aacchhee%.github%.io/brickstudio/") then
    -- Behold studentens endringer i kodecellene på prosjektsiden.
    el.attributes.target = "_blank"
    el.attributes.rel = "noopener"
    return el
  end
end
