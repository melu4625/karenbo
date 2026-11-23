-- 原稿の見出しと「意味：/例文：/和訳：/メモ：」の行に、デザイン用のクラス（EPUB）と
-- スタイル名（Word の custom-style）を付ける。原稿（src/*.md）は普通の Markdown のまま書ける。
local FIELDS = { ["意味"] = "meaning", ["例文"] = "example", ["和訳"] = "translation", ["メモ"] = "memo" }
local STYLE = { meaning = "Meaning", example = "Example", translation = "Translation", memo = "Memo" }

local function attr(class, style, extra)
  local kv = extra or {}
  if style then kv["custom-style"] = style end
  return pandoc.Attr("", { class }, kv)
end

local function span(text, class, style, extra)
  return pandoc.Span({ pandoc.Str(text) }, attr(class, style, extra))
end

-- 改行で区切られた4行の段落 → 項目ごとの Div。型が違う段落は nil を返して触らない
local function fields(para)
  local lines, cur = {}, pandoc.List()
  for _, el in ipairs(para.content) do
    if el.t == "LineBreak" then
      lines[#lines + 1], cur = cur, pandoc.List()
    else
      cur:insert(el)
    end
  end
  lines[#lines + 1] = cur

  local out = pandoc.List()
  for _, line in ipairs(lines) do
    local first = line[1]
    if not first or first.t ~= "Str" then return nil end
    local label, rest = first.text:match("^(.-)：(.*)$")
    local kind = label and FIELDS[label]
    if not kind then return nil end
    local body = pandoc.List()
    if rest ~= "" then body:insert(pandoc.Str(rest)) end
    for i = 2, #line do body:insert(line[i]) end
    if kind == "example" then
      body = { pandoc.Span(body, pandoc.Attr("", { "en" }, { lang = "en" })) }
    end
    local content = pandoc.List({ span(label, "label", "Label"), pandoc.Space() })
    content:extend(body)
    out:insert(pandoc.Div({ pandoc.Para(content) }, attr(kind, STYLE[kind])))
  end
  return pandoc.Div(out, pandoc.Attr("", { "fields" }))
end

function Pandoc(doc)
  local n, phrase = 0, false
  local blocks = pandoc.List()
  for _, b in ipairs(doc.blocks) do
    if b.t == "Header" and b.level == 1 then
      local num, title = pandoc.utils.stringify(b):match("^(第%d+章)%s+(.+)$")
      if num then
        if not phrase and title:find("フレーズ") then phrase, n = true, 0 end
        b.content = { span(num, "chapter-num", "Chapter Number"), pandoc.Space(), span(title, "chapter-title") }
      end
      blocks:insert(b)
    elseif b.t == "Header" and b.level == 2 then
      local name, pos = pandoc.utils.stringify(b):match("^(.-)（(.-)）$")
      if name then
        n = n + 1
        local no = phrase and string.format("PHRASE %02d", n) or string.format("No.%03d", n)
        b.content = {
          span(no, "num", "Entry Number"), pandoc.Space(),
          span(name, "hw", nil, { lang = "en" }), pandoc.Space(),
          span(pos, "pos", "Part of Speech"),
        }
      end
      blocks:insert(b)
    elseif b.t == "Para" then
      blocks:insert(fields(b) or b)
    else
      blocks:insert(b)
    end
  end
  doc.blocks = blocks
  return doc
end
