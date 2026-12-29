Last updated: 2026-12-05

# مكتبة xmldiff للغة APL

مكتبة xmldiff للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `xmldiff`.

## التثبيت

```
عمار مكتبة تحميل xmldiff
```

أو من داخل مشروعك:

```apl
استورد xmldiff
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `xmldiff`، فلازم تكون متسطبة:

```
pip install xmldiff
```

## الكلمات اللي بتضيفها

**138 عنصراً عربياً** (الدوال: 120، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كسملديف_اكتيونس_أدرج_اتريب` | `xmldiff.actions.InsertAttrib` | دالة |
| `كسملديف_اكتيونس_أدرج_كومينت` | `xmldiff.actions.InsertComment` | دالة |
| `كسملديف_اكتيونس_أدرج_ناميسباك` | `xmldiff.actions.InsertNamespace` | دالة |
| `كسملديف_اكتيونس_أدرج_نود` | `xmldiff.actions.InsertNode` | دالة |
| `كسملديف_اكتيونس_احذف_اتريب` | `xmldiff.actions.DeleteAttrib` | دالة |
| `كسملديف_اكتيونس_احذف_ناميسباك` | `xmldiff.actions.DeleteNamespace` | دالة |
| `كسملديف_اكتيونس_احذف_نود` | `xmldiff.actions.DeleteNode` | دالة |
| `كسملديف_اكتيونس_حدّث_اتريب` | `xmldiff.actions.UpdateAttrib` | دالة |
| `كسملديف_اكتيونس_حدّث_نص_بعد` | `xmldiff.actions.UpdateTextAfter` | دالة |
| `كسملديف_اكتيونس_حدّث_نص_ين` | `xmldiff.actions.UpdateTextIn` | دالة |
| `كسملديف_اكتيونس_رينام_اتريب` | `xmldiff.actions.RenameAttrib` | دالة |
| `كسملديف_اكتيونس_رينام_نود` | `xmldiff.actions.RenameNode` | دالة |
| `كسملديف_اكتيونس_موف_نود` | `xmldiff.actions.MoveNode` | دالة |
| `كسملديف_باتش_باتشير` | `xmldiff.patch.Patcher` | دالة |
| `كسملديف_باتش_باتشير_باتش` | `xmldiff.patch.Patcher.patch` | دالة |
| `كسملديف_باتش_باتشير_هاندل_اكتيون` | `xmldiff.patch.Patcher.handle_action` | دالة |
| `كسملديف_باتش_ديف_بارسير` | `xmldiff.patch.DiffParser` | دالة |
| `كسملديف_باتش_ديف_بارسير_بارس` | `xmldiff.patch.DiffParser.parse` | دالة |
| `كسملديف_باتش_ديف_بارسير_ماك_اكتيون` | `xmldiff.patch.DiffParser.make_action` | دالة |
| `كسملديف_ديف_ديفير` | `xmldiff.diff.Differ` | دالة |
| `كسملديف_ديف_ديفير_ألحق_طابق` | `xmldiff.diff.Differ.append_match` | دالة |
| `كسملديف_ديف_ديفير_اليجن_تشيلدرين` | `xmldiff.diff.Differ.align_children` | دالة |
| `كسملديف_ديف_ديفير_امسح` | `xmldiff.diff.Differ.clear` | دالة |
| `كسملديف_ديف_ديفير_تشيلد_راتيو` | `xmldiff.diff.Differ.child_ratio` | دالة |
| `كسملديف_ديف_ديفير_جد_بوس` | `xmldiff.diff.Differ.find_pos` | دالة |
| `كسملديف_ديف_ديفير_حدّث_نود_اتر` | `xmldiff.diff.Differ.update_node_attr` | دالة |
| `كسملديف_ديف_ديفير_حدّث_نود_تاج` | `xmldiff.diff.Differ.update_node_tag` | دالة |
| `كسملديف_ديف_ديفير_حدّث_نود_نص` | `xmldiff.diff.Differ.update_node_text` | دالة |
| `كسملديف_ديف_ديفير_ديف` | `xmldiff.diff.Differ.diff` | دالة |
| `كسملديف_ديف_ديفير_ضبط_تريس` | `xmldiff.diff.Differ.set_trees` | دالة |
| `كسملديف_ديف_ديفير_طابق` | `xmldiff.diff.Differ.match` | دالة |
| `كسملديف_ديف_ديفير_ليف_راتيو` | `xmldiff.diff.Differ.leaf_ratio` | دالة |
| `كسملديف_ديف_ديفير_نود_اتريبس` | `xmldiff.diff.Differ.node_attribs` | دالة |
| `كسملديف_ديف_ديفير_نود_راتيو` | `xmldiff.diff.Differ.node_ratio` | دالة |
| `كسملديف_ديف_ديفير_نود_نص` | `xmldiff.diff.Differ.node_text` | دالة |
| `كسملديف_ديف_طابق_باتش_باتش_وبج` | `xmldiff.diff_match_patch.patch_obj` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش` | `xmldiff.diff_match_patch.diff_match_patch` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_أضف_بادينج` | `xmldiff.diff_match_patch.diff_match_patch.patch_addPadding` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_أضف_كونتيكست` | `xmldiff.diff_match_patch.diff_match_patch.patch_addContext` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_إلى_نص` | `xmldiff.diff_match_patch.diff_match_patch.patch_toText` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_ابلي` | `xmldiff.diff_match_patch.diff_match_patch.patch_apply` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_ديب_انسخ` | `xmldiff.diff_match_patch.diff_match_patch.patch_deepCopy` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_فروم_نص` | `xmldiff.diff_match_patch.diff_match_patch.patch_fromText` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_قسّم_أقصى` | `xmldiff.diff_match_patch.diff_match_patch.patch_splitMax` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_باتش_ماك` | `xmldiff.diff_match_patch.diff_match_patch.patch_make` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_أسطر_إلى_تشارس` | `xmldiff.diff_match_patch.diff_match_patch.diff_linesToChars` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_إلى_فرق` | `xmldiff.diff_match_patch.diff_match_patch.diff_toDelta` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_بريتي_هتمل` | `xmldiff.diff_match_patch.diff_match_patch.diff_prettyHtml` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_تشارس_إلى_أسطر` | `xmldiff.diff_match_patch.diff_match_patch.diff_charsToLines` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_تنصيف` | `xmldiff.diff_match_patch.diff_match_patch.diff_bisect` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_تنصيف_قسّم` | `xmldiff.diff_match_patch.diff_match_patch.diff_bisectSplit` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_سطر_نمط` | `xmldiff.diff_match_patch.diff_match_patch.diff_lineMode` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_فروم_فرق` | `xmldiff.diff_match_patch.diff_match_patch.diff_fromDelta` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كس_فهرس` | `xmldiff.diff_match_patch.diff_match_patch.diff_xIndex` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كلينوب_سيمانتيك` | `xmldiff.diff_match_patch.diff_match_patch.diff_cleanupSemantic` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كلينوب_سيمانتيك_لوسليس` | `xmldiff.diff_match_patch.diff_match_patch.diff_cleanupSemanticLossless` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كلينوب_ميرج` | `xmldiff.diff_match_patch.diff_match_patch.diff_cleanupMerge` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كلينوب_يفيسينسي` | `xmldiff.diff_match_patch.diff_match_patch.diff_cleanupEfficiency` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كومبوت` | `xmldiff.diff_match_patch.diff_match_patch.diff_compute` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كومون_بريفيكس` | `xmldiff.diff_match_patch.diff_match_patch.diff_commonPrefix` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كومون_سوفيكس` | `xmldiff.diff_match_patch.diff_match_patch.diff_commonSuffix` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_كومون_وفيرلاب` | `xmldiff.diff_match_patch.diff_match_patch.diff_commonOverlap` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_ليفينشتين` | `xmldiff.diff_match_patch.diff_match_patch.diff_levenshtein` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_مين` | `xmldiff.diff_match_patch.diff_match_patch.diff_main` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_نص_1` | `xmldiff.diff_match_patch.diff_match_patch.diff_text1` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_نص_2` | `xmldiff.diff_match_patch.diff_match_patch.diff_text2` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_ديف_هالف_طابق` | `xmldiff.diff_match_patch.diff_match_patch.diff_halfMatch` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_طابق_الفابيت` | `xmldiff.diff_match_patch.diff_match_patch.match_alphabet` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_طابق_بيتاب` | `xmldiff.diff_match_patch.diff_match_patch.match_bitap` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_طابق_مين` | `xmldiff.diff_match_patch.diff_match_patch.match_main` | دالة |
| `كسملديف_فورماتينج_XML_فورماتير` | `xmldiff.formatting.XMLFormatter` | دالة |
| `كسملديف_فورماتينج_XML_فورماتير_بريبار` | `xmldiff.formatting.XMLFormatter.prepare` | دالة |
| `كسملديف_فورماتينج_XML_فورماتير_ريندير` | `xmldiff.formatting.XMLFormatter.render` | دالة |
| `كسملديف_فورماتينج_XML_فورماتير_فورمات` | `xmldiff.formatting.XMLFormatter.format` | دالة |
| `كسملديف_فورماتينج_XML_فورماتير_فيناليز` | `xmldiff.formatting.XMLFormatter.finalize` | دالة |
| `كسملديف_فورماتينج_XML_فورماتير_هاندل_اكتيون` | `xmldiff.formatting.XMLFormatter.handle_action` | دالة |
| `كسملديف_فورماتينج_أساس_فورماتير` | `xmldiff.formatting.BaseFormatter` | دالة |
| `كسملديف_فورماتينج_أساس_فورماتير_بريبار` | `xmldiff.formatting.BaseFormatter.prepare` | دالة |
| `كسملديف_فورماتينج_أساس_فورماتير_فورمات` | `xmldiff.formatting.BaseFormatter.format` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ماكير` | `xmldiff.formatting.PlaceholderMaker` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ماكير_جلب_بلاسيهولدير` | `xmldiff.formatting.PlaceholderMaker.get_placeholder` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ماكير_دو_تري` | `xmldiff.formatting.PlaceholderMaker.do_tree` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ماكير_دو_يليمينت` | `xmldiff.formatting.PlaceholderMaker.do_element` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ماكير_قسّم_نص` | `xmldiff.formatting.PlaceholderMaker.split_string` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ماكير_مارك_ديف` | `xmldiff.formatting.PlaceholderMaker.mark_diff` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ماكير_هل_بلاسيهولدير` | `xmldiff.formatting.PlaceholderMaker.is_placeholder` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ماكير_هل_فورماتينج` | `xmldiff.formatting.PlaceholderMaker.is_formatting` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ماكير_وراب_ديف` | `xmldiff.formatting.PlaceholderMaker.wrap_diff` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ماكير_وندو_تري` | `xmldiff.formatting.PlaceholderMaker.undo_tree` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ماكير_وندو_نص` | `xmldiff.formatting.PlaceholderMaker.undo_string` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ماكير_وندو_يليمينت` | `xmldiff.formatting.PlaceholderMaker.undo_element` | دالة |
| `كسملديف_فورماتينج_بلاسيهولدير_ينتري` | `xmldiff.formatting.PlaceholderEntry` | دالة |
| `كسملديف_فورماتينج_ديف_فورماتير` | `xmldiff.formatting.DiffFormatter` | دالة |
| `كسملديف_فورماتينج_ديف_فورماتير_بريبار` | `xmldiff.formatting.DiffFormatter.prepare` | دالة |
| `كسملديف_فورماتينج_ديف_فورماتير_فورمات` | `xmldiff.formatting.DiffFormatter.format` | دالة |
| `كسملديف_فورماتينج_ديف_فورماتير_فيناليز` | `xmldiff.formatting.DiffFormatter.finalize` | دالة |
| `كسملديف_فورماتينج_ديف_فورماتير_هاندل_اكتيون` | `xmldiff.formatting.DiffFormatter.handle_action` | دالة |
| `كسملديف_فورماتينج_كسمل_ديف_فورماتير` | `xmldiff.formatting.XmlDiffFormatter` | دالة |
| `كسملديف_فورماتينج_كسمل_ديف_فورماتير_بريبار` | `xmldiff.formatting.XmlDiffFormatter.prepare` | دالة |
| `كسملديف_فورماتينج_كسمل_ديف_فورماتير_فورمات` | `xmldiff.formatting.XmlDiffFormatter.format` | دالة |
| `كسملديف_فورماتينج_كسمل_ديف_فورماتير_فيناليز` | `xmldiff.formatting.XmlDiffFormatter.finalize` | دالة |
| `كسملديف_فورماتينج_كسمل_ديف_فورماتير_هاندل_اكتيون` | `xmldiff.formatting.XmlDiffFormatter.handle_action` | دالة |
| `كسملديف_مين_باتش_تري` | `xmldiff.main.patch_tree` | دالة |
| `كسملديف_مين_باتش_كوماند` | `xmldiff.main.patch_command` | دالة |
| `كسملديف_مين_باتش_ملف` | `xmldiff.main.patch_file` | دالة |
| `كسملديف_مين_باتش_نص` | `xmldiff.main.patch_text` | دالة |
| `كسملديف_مين_ديف_تريس` | `xmldiff.main.diff_trees` | دالة |
| `كسملديف_مين_ديف_تيكستس` | `xmldiff.main.diff_texts` | دالة |
| `كسملديف_مين_ديف_فيليس` | `xmldiff.main.diff_files` | دالة |
| `كسملديف_مين_ديف_كوماند` | `xmldiff.main.diff_command` | دالة |
| `كسملديف_مين_فاليدات_F` | `xmldiff.main.validate_F` | دالة |
| `كسملديف_مين_ماك_باتش_بارسير` | `xmldiff.main.make_patch_parser` | دالة |
| `كسملديف_مين_ماك_ديف_بارسير` | `xmldiff.main.make_diff_parser` | دالة |
| `كسملديف_وتيلس_اعكس_بوست_وردير_ترافيرس` | `xmldiff.utils.reverse_post_order_traverse` | دالة |
| `كسملديف_وتيلس_الأطول_كومون_سوبسيكوينك` | `xmldiff.utils.longest_common_subsequence` | دالة |
| `كسملديف_وتيلس_بريدث_أول_ترافيرس` | `xmldiff.utils.breadth_first_traverse` | دالة |
| `كسملديف_وتيلس_بوست_وردير_ترافيرس` | `xmldiff.utils.post_order_traverse` | دالة |
| `كسملديف_وتيلس_جيتباث` | `xmldiff.utils.getpath` | دالة |
| `كسملديف_وتيلس_كلينوب_وهيتيسباك` | `xmldiff.utils.cleanup_whitespace` | دالة |
| `كسملديف_وتيلس_ماك_اسي_تري` | `xmldiff.utils.make_ascii_tree` | دالة |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_DIFF_EQUAL` | `xmldiff.diff_match_patch.diff_match_patch.DIFF_EQUAL` | ثابت |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_DIFF_أدرج` | `xmldiff.diff_match_patch.diff_match_patch.DIFF_INSERT` | ثابت |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_DIFF_احذف` | `xmldiff.diff_match_patch.diff_match_patch.DIFF_DELETE` | ثابت |
| `كسملديف_ديف_طابق_باتش_ديف_طابق_باتش_DIFF_ريبلاك` | `xmldiff.diff_match_patch.diff_match_patch.DIFF_REPLACE` | ثابت |
| `كسملديف_فورماتينج_DIFF_NS` | `xmldiff.formatting.DIFF_NS` | ثابت |
| `كسملديف_فورماتينج_DIFF_بريفيكس` | `xmldiff.formatting.DIFF_PREFIX` | ثابت |
| `كسملديف_فورماتينج_T_CLOSE` | `xmldiff.formatting.T_CLOSE` | ثابت |
| `كسملديف_فورماتينج_T_OPEN` | `xmldiff.formatting.T_OPEN` | ثابت |
| `كسملديف_فورماتينج_T_سينجل` | `xmldiff.formatting.T_SINGLE` | ثابت |
| `كسملديف_فورماتينج_WS_BOTH` | `xmldiff.formatting.WS_BOTH` | ثابت |
| `كسملديف_فورماتينج_WS_NONE` | `xmldiff.formatting.WS_NONE` | ثابت |
| `كسملديف_فورماتينج_WS_TAGS` | `xmldiff.formatting.WS_TAGS` | ثابت |
| `كسملديف_فورماتينج_WS_TEXT` | `xmldiff.formatting.WS_TEXT` | ثابت |
| `كسملديف_فورماتينج_أدرج_NAME` | `xmldiff.formatting.INSERT_NAME` | ثابت |
| `كسملديف_فورماتينج_احذف_NAME` | `xmldiff.formatting.DELETE_NAME` | ثابت |
| `كسملديف_فورماتينج_بلاسيهولدير_START` | `xmldiff.formatting.PLACEHOLDER_START` | ثابت |
| `كسملديف_فورماتينج_ريبلاك_NAME` | `xmldiff.formatting.REPLACE_NAME` | ثابت |
| `كسملديف_فورماتينج_رينام_NAME` | `xmldiff.formatting.RENAME_NAME` | ثابت |
