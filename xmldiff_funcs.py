"""مولّد تلقائياً — مكتبة xmldiff لـ APL.

مكتبة xmldiff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xmldiff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XMLDIFF_FUNCS = {
    "كسملديف_اكتيونس_أدرج_اتريب": "xmldiff.actions.InsertAttrib",
    "كسملديف_اكتيونس_أدرج_كومينت": "xmldiff.actions.InsertComment",
    "كسملديف_اكتيونس_أدرج_ناميسباك": "xmldiff.actions.InsertNamespace",
    "كسملديف_اكتيونس_أدرج_نود": "xmldiff.actions.InsertNode",
    "كسملديف_اكتيونس_احذف_اتريب": "xmldiff.actions.DeleteAttrib",
    "كسملديف_اكتيونس_احذف_ناميسباك": "xmldiff.actions.DeleteNamespace",
    "كسملديف_اكتيونس_احذف_نود": "xmldiff.actions.DeleteNode",
    "كسملديف_اكتيونس_حدّث_اتريب": "xmldiff.actions.UpdateAttrib",
    "كسملديف_اكتيونس_حدّث_نص_بعد": "xmldiff.actions.UpdateTextAfter",
    "كسملديف_اكتيونس_حدّث_نص_ين": "xmldiff.actions.UpdateTextIn",
    "كسملديف_اكتيونس_رينام_اتريب": "xmldiff.actions.RenameAttrib",
    "كسملديف_اكتيونس_رينام_نود": "xmldiff.actions.RenameNode",
    "كسملديف_اكتيونس_موف_نود": "xmldiff.actions.MoveNode",
    "كسملديف_باتش_باتشير": "xmldiff.patch.Patcher",
    "كسملديف_باتش_باتشير_باتش": "xmldiff.patch.Patcher.patch",
    "كسملديف_باتش_باتشير_هاندل_اكتيون": "xmldiff.patch.Patcher.handle_action",
    "كسملديف_باتش_ديف_بارسير": "xmldiff.patch.DiffParser",
    "كسملديف_باتش_ديف_بارسير_بارس": "xmldiff.patch.DiffParser.parse",
    "كسملديف_باتش_ديف_بارسير_ماك_اكتيون": "xmldiff.patch.DiffParser.make_action",
    "كسملديف_ديف_ديفير": "xmldiff.diff.Differ",
    "كسملديف_ديف_ديفير_ألحق_طابق": "xmldiff.diff.Differ.append_match",
    "كسملديف_ديف_ديفير_اليجن_تشيلدرين": "xmldiff.diff.Differ.align_children",
    "كسملديف_ديف_ديفير_امسح": "xmldiff.diff.Differ.clear",
    "كسملديف_ديف_ديفير_تشيلد_راتيو": "xmldiff.diff.Differ.child_ratio",
    "كسملديف_ديف_ديفير_جد_بوس": "xmldiff.diff.Differ.find_pos",
    "كسملديف_ديف_ديفير_حدّث_نود_اتر": "xmldiff.diff.Differ.update_node_attr",
    "كسملديف_ديف_ديفير_حدّث_نود_تاج": "xmldiff.diff.Differ.update_node_tag",
    "كسملديف_ديف_ديفير_حدّث_نود_نص": "xmldiff.diff.Differ.update_node_text",
    "كسملديف_ديف_ديفير_ديف": "xmldiff.diff.Differ.diff",
    "كسملديف_ديف_ديفير_ضبط_تريس": "xmldiff.diff.Differ.set_trees",
    "كسملديف_ديف_ديفير_طابق": "xmldiff.diff.Differ.match",
    "كسملديف_ديف_ديفير_ليف_راتيو": "xmldiff.diff.Differ.leaf_ratio",
    "كسملديف_ديف_ديفير_نود_اتريبس": "xmldiff.diff.Differ.node_attribs",
    "كسملديف_ديف_ديفير_نود_راتيو": "xmldiff.diff.Differ.node_ratio",
    "كسملديف_ديف_ديفير_نود_نص": "xmldiff.diff.Differ.node_text",
    "كسملديف_ديف_طابق_باتش_باتش_وبج": "xmldiff.diff_match_patch.patch_obj",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش": "xmldiff.diff_match_patch.diff_match_patch",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_أضف_بادينج": "xmldiff.diff_match_patch.diff_match_patch.patch_addPadding",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_أضف_كونتيكست": "xmldiff.diff_match_patch.diff_match_patch.patch_addContext",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_إلى_نص": "xmldiff.diff_match_patch.diff_match_patch.patch_toText",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_ابلي": "xmldiff.diff_match_patch.diff_match_patch.patch_apply",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_ديب_انسخ": "xmldiff.diff_match_patch.diff_match_patch.patch_deepCopy",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_فروم_نص": "xmldiff.diff_match_patch.diff_match_patch.patch_fromText",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_قسّم_أقصى": "xmldiff.diff_match_patch.diff_match_patch.patch_splitMax",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_ماك": "xmldiff.diff_match_patch.diff_match_patch.patch_make",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_أسطر_إلى_تشارس": "xmldiff.diff_match_patch.diff_match_patch.diff_linesToChars",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_إلى_فرق": "xmldiff.diff_match_patch.diff_match_patch.diff_toDelta",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_بريتي_هتمل": "xmldiff.diff_match_patch.diff_match_patch.diff_prettyHtml",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_تشارس_إلى_أسطر": "xmldiff.diff_match_patch.diff_match_patch.diff_charsToLines",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_تنصيف": "xmldiff.diff_match_patch.diff_match_patch.diff_bisect",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_تنصيف_قسّم": "xmldiff.diff_match_patch.diff_match_patch.diff_bisectSplit",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_سطر_نمط": "xmldiff.diff_match_patch.diff_match_patch.diff_lineMode",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_فروم_فرق": "xmldiff.diff_match_patch.diff_match_patch.diff_fromDelta",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كس_فهرس": "xmldiff.diff_match_patch.diff_match_patch.diff_xIndex",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كلينوب_سيمانتيك": "xmldiff.diff_match_patch.diff_match_patch.diff_cleanupSemantic",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كلينوب_سيمانتيك_لوسليس": "xmldiff.diff_match_patch.diff_match_patch.diff_cleanupSemanticLossless",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كلينوب_ميرج": "xmldiff.diff_match_patch.diff_match_patch.diff_cleanupMerge",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كلينوب_يفيسينسي": "xmldiff.diff_match_patch.diff_match_patch.diff_cleanupEfficiency",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كومبوت": "xmldiff.diff_match_patch.diff_match_patch.diff_compute",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كومون_بريفيكس": "xmldiff.diff_match_patch.diff_match_patch.diff_commonPrefix",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كومون_سوفيكس": "xmldiff.diff_match_patch.diff_match_patch.diff_commonSuffix",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كومون_وفيرلاب": "xmldiff.diff_match_patch.diff_match_patch.diff_commonOverlap",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_ليفينشتين": "xmldiff.diff_match_patch.diff_match_patch.diff_levenshtein",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_مين": "xmldiff.diff_match_patch.diff_match_patch.diff_main",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_نص_1": "xmldiff.diff_match_patch.diff_match_patch.diff_text1",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_نص_2": "xmldiff.diff_match_patch.diff_match_patch.diff_text2",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_هالف_طابق": "xmldiff.diff_match_patch.diff_match_patch.diff_halfMatch",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_طابق_الفابيت": "xmldiff.diff_match_patch.diff_match_patch.match_alphabet",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_طابق_بيتاب": "xmldiff.diff_match_patch.diff_match_patch.match_bitap",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_طابق_مين": "xmldiff.diff_match_patch.diff_match_patch.match_main",
    "كسملديف_فورماتينج_XML_فورماتير": "xmldiff.formatting.XMLFormatter",
    "كسملديف_فورماتينج_XML_فورماتير_بريبار": "xmldiff.formatting.XMLFormatter.prepare",
    "كسملديف_فورماتينج_XML_فورماتير_ريندير": "xmldiff.formatting.XMLFormatter.render",
    "كسملديف_فورماتينج_XML_فورماتير_فورمات": "xmldiff.formatting.XMLFormatter.format",
    "كسملديف_فورماتينج_XML_فورماتير_فيناليز": "xmldiff.formatting.XMLFormatter.finalize",
    "كسملديف_فورماتينج_XML_فورماتير_هاندل_اكتيون": "xmldiff.formatting.XMLFormatter.handle_action",
    "كسملديف_فورماتينج_أساس_فورماتير": "xmldiff.formatting.BaseFormatter",
    "كسملديف_فورماتينج_أساس_فورماتير_بريبار": "xmldiff.formatting.BaseFormatter.prepare",
    "كسملديف_فورماتينج_أساس_فورماتير_فورمات": "xmldiff.formatting.BaseFormatter.format",
    "كسملديف_فورماتينج_بلاسيهولدير_ماكير": "xmldiff.formatting.PlaceholderMaker",
    "كسملديف_فورماتينج_بلاسيهولدير_ماكير_جلب_بلاسيهولدير": "xmldiff.formatting.PlaceholderMaker.get_placeholder",
    "كسملديف_فورماتينج_بلاسيهولدير_ماكير_دو_تري": "xmldiff.formatting.PlaceholderMaker.do_tree",
    "كسملديف_فورماتينج_بلاسيهولدير_ماكير_دو_يليمينت": "xmldiff.formatting.PlaceholderMaker.do_element",
    "كسملديف_فورماتينج_بلاسيهولدير_ماكير_قسّم_نص": "xmldiff.formatting.PlaceholderMaker.split_string",
    "كسملديف_فورماتينج_بلاسيهولدير_ماكير_مارك_ديف": "xmldiff.formatting.PlaceholderMaker.mark_diff",
    "كسملديف_فورماتينج_بلاسيهولدير_ماكير_هل_بلاسيهولدير": "xmldiff.formatting.PlaceholderMaker.is_placeholder",
    "كسملديف_فورماتينج_بلاسيهولدير_ماكير_هل_فورماتينج": "xmldiff.formatting.PlaceholderMaker.is_formatting",
    "كسملديف_فورماتينج_بلاسيهولدير_ماكير_وراب_ديف": "xmldiff.formatting.PlaceholderMaker.wrap_diff",
    "كسملديف_فورماتينج_بلاسيهولدير_ماكير_وندو_تري": "xmldiff.formatting.PlaceholderMaker.undo_tree",
    "كسملديف_فورماتينج_بلاسيهولدير_ماكير_وندو_نص": "xmldiff.formatting.PlaceholderMaker.undo_string",
    "كسملديف_فورماتينج_بلاسيهولدير_ماكير_وندو_يليمينت": "xmldiff.formatting.PlaceholderMaker.undo_element",
    "كسملديف_فورماتينج_بلاسيهولدير_ينتري": "xmldiff.formatting.PlaceholderEntry",
    "كسملديف_فورماتينج_ديف_فورماتير": "xmldiff.formatting.DiffFormatter",
    "كسملديف_فورماتينج_ديف_فورماتير_بريبار": "xmldiff.formatting.DiffFormatter.prepare",
    "كسملديف_فورماتينج_ديف_فورماتير_فورمات": "xmldiff.formatting.DiffFormatter.format",
    "كسملديف_فورماتينج_ديف_فورماتير_فيناليز": "xmldiff.formatting.DiffFormatter.finalize",
    "كسملديف_فورماتينج_ديف_فورماتير_هاندل_اكتيون": "xmldiff.formatting.DiffFormatter.handle_action",
    "كسملديف_فورماتينج_كسمل_ديف_فورماتير": "xmldiff.formatting.XmlDiffFormatter",
    "كسملديف_فورماتينج_كسمل_ديف_فورماتير_بريبار": "xmldiff.formatting.XmlDiffFormatter.prepare",
    "كسملديف_فورماتينج_كسمل_ديف_فورماتير_فورمات": "xmldiff.formatting.XmlDiffFormatter.format",
    "كسملديف_فورماتينج_كسمل_ديف_فورماتير_فيناليز": "xmldiff.formatting.XmlDiffFormatter.finalize",
    "كسملديف_فورماتينج_كسمل_ديف_فورماتير_هاندل_اكتيون": "xmldiff.formatting.XmlDiffFormatter.handle_action",
    "كسملديف_مين_باتش_تري": "xmldiff.main.patch_tree",
    "كسملديف_مين_باتش_كوماند": "xmldiff.main.patch_command",
    "كسملديف_مين_باتش_ملف": "xmldiff.main.patch_file",
    "كسملديف_مين_باتش_نص": "xmldiff.main.patch_text",
    "كسملديف_مين_ديف_تريس": "xmldiff.main.diff_trees",
    "كسملديف_مين_ديف_تيكستس": "xmldiff.main.diff_texts",
    "كسملديف_مين_ديف_فيليس": "xmldiff.main.diff_files",
    "كسملديف_مين_ديف_كوماند": "xmldiff.main.diff_command",
    "كسملديف_مين_فاليدات_F": "xmldiff.main.validate_F",
    "كسملديف_مين_ماك_باتش_بارسير": "xmldiff.main.make_patch_parser",
    "كسملديف_مين_ماك_ديف_بارسير": "xmldiff.main.make_diff_parser",
    "كسملديف_وتيلس_اعكس_بوست_وردير_ترافيرس": "xmldiff.utils.reverse_post_order_traverse",
    "كسملديف_وتيلس_الأطول_كومون_سوبسيكوينك": "xmldiff.utils.longest_common_subsequence",
    "كسملديف_وتيلس_بريدث_أول_ترافيرس": "xmldiff.utils.breadth_first_traverse",
    "كسملديف_وتيلس_بوست_وردير_ترافيرس": "xmldiff.utils.post_order_traverse",
    "كسملديف_وتيلس_جيتباث": "xmldiff.utils.getpath",
    "كسملديف_وتيلس_كلينوب_وهيتيسباك": "xmldiff.utils.cleanup_whitespace",
    "كسملديف_وتيلس_ماك_اسي_تري": "xmldiff.utils.make_ascii_tree",
}

XMLDIFF_CONSTS = {
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_DIFF_EQUAL": "xmldiff.diff_match_patch.diff_match_patch.DIFF_EQUAL",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_DIFF_أدرج": "xmldiff.diff_match_patch.diff_match_patch.DIFF_INSERT",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_DIFF_احذف": "xmldiff.diff_match_patch.diff_match_patch.DIFF_DELETE",
    "كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_DIFF_ريبلاك": "xmldiff.diff_match_patch.diff_match_patch.DIFF_REPLACE",
    "كسملديف_فورماتينج_DIFF_NS": "xmldiff.formatting.DIFF_NS",
    "كسملديف_فورماتينج_DIFF_بريفيكس": "xmldiff.formatting.DIFF_PREFIX",
    "كسملديف_فورماتينج_T_CLOSE": "xmldiff.formatting.T_CLOSE",
    "كسملديف_فورماتينج_T_OPEN": "xmldiff.formatting.T_OPEN",
    "كسملديف_فورماتينج_T_سينجل": "xmldiff.formatting.T_SINGLE",
    "كسملديف_فورماتينج_WS_BOTH": "xmldiff.formatting.WS_BOTH",
    "كسملديف_فورماتينج_WS_NONE": "xmldiff.formatting.WS_NONE",
    "كسملديف_فورماتينج_WS_TAGS": "xmldiff.formatting.WS_TAGS",
    "كسملديف_فورماتينج_WS_TEXT": "xmldiff.formatting.WS_TEXT",
    "كسملديف_فورماتينج_أدرج_NAME": "xmldiff.formatting.INSERT_NAME",
    "كسملديف_فورماتينج_احذف_NAME": "xmldiff.formatting.DELETE_NAME",
    "كسملديف_فورماتينج_بلاسيهولدير_START": "xmldiff.formatting.PLACEHOLDER_START",
    "كسملديف_فورماتينج_ريبلاك_NAME": "xmldiff.formatting.REPLACE_NAME",
    "كسملديف_فورماتينج_رينام_NAME": "xmldiff.formatting.RENAME_NAME",
}

IMPORT_MODULES = ['xmldiff', 'xmldiff.actions', 'xmldiff.diff', 'xmldiff.diff_match_patch', 'xmldiff.formatting', 'xmldiff.main', 'xmldiff.patch', 'xmldiff.utils']
IMPORT_CHECK = r"(?<![\w.])(?:xmldiff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XMLDIFF_HELP = [
    "# xmldiff - مكتبة xmldiff للغة APL",
]

_XMLDIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xmldiff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XMLDIFF_CONSTS:
        return XMLDIFF_CONSTS[word]
    if word in XMLDIFF_FUNCS:
        return XMLDIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XMLDIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XMLDIFF_TOKEN.sub(_xmldiff_replace, text)
