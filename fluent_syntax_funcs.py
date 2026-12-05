"""مولّد تلقائياً — مكتبة fluent_syntax لـ APL.

مكتبة fluent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fluent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLUENT_SYNTAX_FUNCS = {
    "فلوينت_سينتاكس_است_أساس_كومينت": "fluent.syntax.ast.BaseComment",
    "فلوينت_سينتاكس_است_أساس_نود": "fluent.syntax.ast.BaseNode",
    "فلوينت_سينتاكس_است_أساس_نود_إلى_جسون": "fluent.syntax.ast.BaseNode.to_json",
    "فلوينت_سينتاكس_است_أساس_نود_كلون": "fluent.syntax.ast.BaseNode.clone",
    "فلوينت_سينتاكس_است_أساس_نود_يكوالس": "fluent.syntax.ast.BaseNode.equals",
    "فلوينت_سينتاكس_است_إلى_جسون": "fluent.syntax.ast.to_json",
    "فلوينت_سينتاكس_است_اتريبوت": "fluent.syntax.ast.Attribute",
    "فلوينت_سينتاكس_است_استدعاء_ارجومينتس": "fluent.syntax.ast.CallArguments",
    "فلوينت_سينتاكس_است_انوتاتيون": "fluent.syntax.ast.Annotation",
    "فلوينت_سينتاكس_است_باتيرن": "fluent.syntax.ast.Pattern",
    "فلوينت_سينتاكس_است_باتيرن_يليمينت": "fluent.syntax.ast.PatternElement",
    "فلوينت_سينتاكس_است_بلاسيبل": "fluent.syntax.ast.Placeable",
    "فلوينت_سينتاكس_است_تيرم": "fluent.syntax.ast.Term",
    "فلوينت_سينتاكس_است_تيرم_ريفيرينك": "fluent.syntax.ast.TermReference",
    "فلوينت_سينتاكس_است_جمّع_كومينت": "fluent.syntax.ast.GroupComment",
    "فلوينت_سينتاكس_است_جونك": "fluent.syntax.ast.Junk",
    "فلوينت_سينتاكس_است_جونك_أضف_انوتاتيون": "fluent.syntax.ast.Junk.add_annotation",
    "فلوينت_سينتاكس_است_رقم_ليتيرال": "fluent.syntax.ast.NumberLiteral",
    "فلوينت_سينتاكس_است_رقم_ليتيرال_بارس": "fluent.syntax.ast.NumberLiteral.parse",
    "فلوينت_سينتاكس_است_ريساورك": "fluent.syntax.ast.Resource",
    "فلوينت_سينتاكس_است_ريساورك_كومينت": "fluent.syntax.ast.ResourceComment",
    "فلوينت_سينتاكس_است_سبان": "fluent.syntax.ast.Span",
    "فلوينت_سينتاكس_است_سكالارس_يكوال": "fluent.syntax.ast.scalars_equal",
    "فلوينت_سينتاكس_است_سيليكت_يكسبريسيون": "fluent.syntax.ast.SelectExpression",
    "فلوينت_سينتاكس_است_سينتاكس_نود": "fluent.syntax.ast.SyntaxNode",
    "فلوينت_سينتاكس_است_سينتاكس_نود_أضف_سبان": "fluent.syntax.ast.SyntaxNode.add_span",
    "فلوينت_سينتاكس_است_فاريابل_ريفيرينك": "fluent.syntax.ast.VariableReference",
    "فلوينت_سينتاكس_است_فاريانت": "fluent.syntax.ast.Variant",
    "فلوينت_سينتاكس_است_فروم_جسون": "fluent.syntax.ast.from_json",
    "فلوينت_سينتاكس_است_فونكتيون_ريفيرينك": "fluent.syntax.ast.FunctionReference",
    "فلوينت_سينتاكس_است_كومينت": "fluent.syntax.ast.Comment",
    "فلوينت_سينتاكس_است_ليتيرال": "fluent.syntax.ast.Literal",
    "فلوينت_سينتاكس_است_ليتيرال_بارس": "fluent.syntax.ast.Literal.parse",
    "فلوينت_سينتاكس_است_ميساج": "fluent.syntax.ast.Message",
    "فلوينت_سينتاكس_است_ميساج_ريفيرينك": "fluent.syntax.ast.MessageReference",
    "فلوينت_سينتاكس_است_ناميد_ارجومينت": "fluent.syntax.ast.NamedArgument",
    "فلوينت_سينتاكس_است_نص_ليتيرال": "fluent.syntax.ast.StringLiteral",
    "فلوينت_سينتاكس_است_نص_ليتيرال_بارس": "fluent.syntax.ast.StringLiteral.parse",
    "فلوينت_سينتاكس_است_نص_يليمينت": "fluent.syntax.ast.TextElement",
    "فلوينت_سينتاكس_است_يدينتيفير": "fluent.syntax.ast.Identifier",
    "فلوينت_سينتاكس_است_يكسبريسيون": "fluent.syntax.ast.Expression",
    "فلوينت_سينتاكس_است_ينتري": "fluent.syntax.ast.Entry",
    "فلوينت_سينتاكس_بارس": "fluent.syntax.parse",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير": "fluent.syntax.parser.FluentParser",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_بارس": "fluent.syntax.parser.FluentParser.parse",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_بارس_ينتري": "fluent.syntax.parser.FluentParser.parse_entry",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_اتريبوت": "fluent.syntax.parser.FluentParser.get_attribute",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_اتريبوتيس": "fluent.syntax.parser.FluentParser.get_attributes",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_استدعاء_ارجومينت": "fluent.syntax.parser.FluentParser.get_call_argument",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_استدعاء_ارجومينتس": "fluent.syntax.parser.FluentParser.get_call_arguments",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_باتيرن": "fluent.syntax.parser.FluentParser.get_pattern",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_بلاسيبل": "fluent.syntax.parser.FluentParser.get_placeable",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_تيرم": "fluent.syntax.parser.FluentParser.get_term",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ديجيتس": "fluent.syntax.parser.FluentParser.get_digits",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_رقم": "fluent.syntax.parser.FluentParser.get_number",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_فاريانت": "fluent.syntax.parser.FluentParser.get_variant",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_فاريانت_مفتاح": "fluent.syntax.parser.FluentParser.get_variant_key",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_فاريانتس": "fluent.syntax.parser.FluentParser.get_variants",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_كومينت": "fluent.syntax.parser.FluentParser.get_comment",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ليتيرال": "fluent.syntax.parser.FluentParser.get_literal",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ميساج": "fluent.syntax.parser.FluentParser.get_message",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_نص": "fluent.syntax.parser.FluentParser.get_string",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_نص_يليمينت": "fluent.syntax.parser.FluentParser.get_text_element",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ونيكود_يسكاب_تسلسل": "fluent.syntax.parser.FluentParser.get_unicode_escape_sequence",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_يدينتيفير": "fluent.syntax.parser.FluentParser.get_identifier",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_يسكاب_تسلسل": "fluent.syntax.parser.FluentParser.get_escape_sequence",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_يكسبريسيون": "fluent.syntax.parser.FluentParser.get_expression",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ينتري": "fluent.syntax.parser.FluentParser.get_entry",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ينتري_ور_جونك": "fluent.syntax.parser.FluentParser.get_entry_or_junk",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ينلين_يكسبريسيون": "fluent.syntax.parser.FluentParser.get_inline_expression",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_ديدينت": "fluent.syntax.parser.FluentParser.dedent",
    "فلوينت_سينتاكس_بارسير_فلوينت_بارسير_ميب_جلب_باتيرن": "fluent.syntax.parser.FluentParser.maybe_get_pattern",
    "فلوينت_سينتاكس_بارسير_ويث_سبان": "fluent.syntax.parser.with_span",
    "فلوينت_سينتاكس_تدفق_بارسير_تدفق": "fluent.syntax.stream.ParserStream",
    "فلوينت_سينتاكس_تدفق_بارسير_تدفق_اطّلع": "fluent.syntax.stream.ParserStream.peek",
    "فلوينت_سينتاكس_تدفق_بارسير_تدفق_التالي": "fluent.syntax.stream.ParserStream.next",
    "فلوينت_سينتاكس_تدفق_بارسير_تدفق_جلب": "fluent.syntax.stream.ParserStream.get",
    "فلوينت_سينتاكس_تدفق_بارسير_تدفق_حرف_عند": "fluent.syntax.stream.ParserStream.char_at",
    "فلوينت_سينتاكس_تدفق_بارسير_تدفق_ريسيت_اطّلع": "fluent.syntax.stream.ParserStream.reset_peek",
    "فلوينت_سينتاكس_تدفق_بارسير_تدفق_سكيب_إلى_اطّلع": "fluent.syntax.stream.ParserStream.skip_to_peek",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق": "fluent.syntax.stream.FluentParserStream",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_اطّلع_بلانك": "fluent.syntax.stream.FluentParserStream.peek_blank",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_اطّلع_بلانك_بلوك": "fluent.syntax.stream.FluentParserStream.peek_blank_block",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_اطّلع_بلانك_ينلين": "fluent.syntax.stream.FluentParserStream.peek_blank_inline",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_خذ_حرف": "fluent.syntax.stream.FluentParserStream.take_char",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_خذ_ديجيت": "fluent.syntax.stream.FluentParserStream.take_digit",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_خذ_هيكس_ديجيت": "fluent.syntax.stream.FluentParserStream.take_hex_digit",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_خذ_يد_بدء": "fluent.syntax.stream.FluentParserStream.take_id_start",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_خذ_يد_حرف": "fluent.syntax.stream.FluentParserStream.take_id_char",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_سكيب_إلى_التالي_ينتري_بدء": "fluent.syntax.stream.FluentParserStream.skip_to_next_entry_start",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_سكيب_بلانك": "fluent.syntax.stream.FluentParserStream.skip_blank",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_سكيب_بلانك_بلوك": "fluent.syntax.stream.FluentParserStream.skip_blank_block",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_سكيب_بلانك_ينلين": "fluent.syntax.stream.FluentParserStream.skip_blank_inline",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_اتريبوت_بدء": "fluent.syntax.stream.FluentParserStream.is_attribute_start",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_التالي_سطر_كومينت": "fluent.syntax.stream.FluentParserStream.is_next_line_comment",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_حرف_باتيرن_كونتينواتيون": "fluent.syntax.stream.FluentParserStream.is_char_pattern_continuation",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_حرف_يد_بدء": "fluent.syntax.stream.FluentParserStream.is_char_id_start",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_رقم_بدء": "fluent.syntax.stream.FluentParserStream.is_number_start",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_فاريانت_بدء": "fluent.syntax.stream.FluentParserStream.is_variant_start",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_قيمة_بدء": "fluent.syntax.stream.FluentParserStream.is_value_start",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_قيمة_كونتينواتيون": "fluent.syntax.stream.FluentParserStream.is_value_continuation",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_يدينتيفير_بدء": "fluent.syntax.stream.FluentParserStream.is_identifier_start",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_يكسبيكت_حرف": "fluent.syntax.stream.FluentParserStream.expect_char",
    "فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_يكسبيكت_سطر_نهاية": "fluent.syntax.stream.FluentParserStream.expect_line_end",
    "فلوينت_سينتاكس_سيرياليز": "fluent.syntax.serialize",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_اتريبوت": "fluent.syntax.serializer.serialize_attribute",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_استدعاء_ارجومينتس": "fluent.syntax.serializer.serialize_call_arguments",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_باتيرن": "fluent.syntax.serializer.serialize_pattern",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_بلاسيبل": "fluent.syntax.serializer.serialize_placeable",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_تيرم": "fluent.syntax.serializer.serialize_term",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_جونك": "fluent.syntax.serializer.serialize_junk",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_فاريانت": "fluent.syntax.serializer.serialize_variant",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_فاريانت_مفتاح": "fluent.syntax.serializer.serialize_variant_key",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_كومينت": "fluent.syntax.serializer.serialize_comment",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_ميساج": "fluent.syntax.serializer.serialize_message",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_ناميد_ارجومينت": "fluent.syntax.serializer.serialize_named_argument",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_يكسبريسيون": "fluent.syntax.serializer.serialize_expression",
    "فلوينت_سينتاكس_سيرياليزير_سيرياليز_يليمينت": "fluent.syntax.serializer.serialize_element",
    "فلوينت_سينتاكس_سيرياليزير_شاولد_بدء_عند_جديد_سطر": "fluent.syntax.serializer.should_start_on_new_line",
    "فلوينت_سينتاكس_سيرياليزير_فلوينت_سيرياليزير": "fluent.syntax.serializer.FluentSerializer",
    "فلوينت_سينتاكس_سيرياليزير_فلوينت_سيرياليزير_سيرياليز": "fluent.syntax.serializer.FluentSerializer.serialize",
    "فلوينت_سينتاكس_سيرياليزير_فلوينت_سيرياليزير_سيرياليز_ينتري": "fluent.syntax.serializer.FluentSerializer.serialize_entry",
    "فلوينت_سينتاكس_سيرياليزير_هل_سيليكت_يكسبر": "fluent.syntax.serializer.is_select_expr",
    "فلوينت_سينتاكس_سيرياليزير_يندينت_يكسيبت_أول_سطر": "fluent.syntax.serializer.indent_except_first_line",
    "فلوينت_سينتاكس_سيرياليزير_ينكلوديس_جديد_سطر": "fluent.syntax.serializer.includes_new_line",
    "فلوينت_سينتاكس_فيسيتور_ترانسفورمير": "fluent.syntax.visitor.Transformer",
    "فلوينت_سينتاكس_فيسيتور_ترانسفورمير_جينيريك_فيسيت": "fluent.syntax.visitor.Transformer.generic_visit",
    "فلوينت_سينتاكس_فيسيتور_ترانسفورمير_فيسيت": "fluent.syntax.visitor.Transformer.visit",
    "فلوينت_سينتاكس_فيسيتور_فيسيتور": "fluent.syntax.visitor.Visitor",
    "فلوينت_سينتاكس_فيسيتور_فيسيتور_جينيريك_فيسيت": "fluent.syntax.visitor.Visitor.generic_visit",
    "فلوينت_سينتاكس_فيسيتور_فيسيتور_فيسيت": "fluent.syntax.visitor.Visitor.visit",
    "فلوينت_سينتاكس_يرورس_بارس_خطأ": "fluent.syntax.errors.ParseError",
    "فلوينت_سينتاكس_يرورس_جلب_خطأ_ميساج": "fluent.syntax.errors.get_error_message",
}

FLUENT_SYNTAX_CONSTS = {
    "فلوينت_سينتاكس_بارسير_EOL": "fluent.syntax.parser.EOL",
    "فلوينت_سينتاكس_تدفق_EOL": "fluent.syntax.stream.EOL",
    "فلوينت_سينتاكس_سيرياليزير_فلوينت_سيرياليزير_HAS_ينتريس": "fluent.syntax.serializer.FluentSerializer.HAS_ENTRIES",
}

IMPORT_MODULES = ['fluent', 'fluent.syntax', 'fluent.syntax.ast', 'fluent.syntax.errors', 'fluent.syntax.parser', 'fluent.syntax.serializer', 'fluent.syntax.stream', 'fluent.syntax.visitor']
IMPORT_CHECK = r"(?<![\w.])(?:fluent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLUENT_SYNTAX_HELP = [
    "# fluent_syntax - مكتبة fluent للغة APL",
]

_FLUENT_SYNTAX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fluent_syntax_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLUENT_SYNTAX_CONSTS:
        return FLUENT_SYNTAX_CONSTS[word]
    if word in FLUENT_SYNTAX_FUNCS:
        return FLUENT_SYNTAX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLUENT_SYNTAX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLUENT_SYNTAX_TOKEN.sub(_fluent_syntax_replace, text)
