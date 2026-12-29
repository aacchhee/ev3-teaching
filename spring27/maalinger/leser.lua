function CodeBlock(el)
  if el.text:find("# Leser fra kode/opptak.py", 1, true) then
    local f = assert(io.open(quarto.project.directory .. "/kode/opptak.py"))
    local s = f:read("*a")
    f:close()
    local reader = assert(s:match("(def les_opptak.-)def hent"))
    el.text = el.text:gsub("# Leser fra kode/opptak.py", function() return reader end)
    return el
  end
end
