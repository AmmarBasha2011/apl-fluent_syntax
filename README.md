# مكتبة fluent_syntax للغة APL

مكتبة fluent للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fluent`.

## التثبيت

```
عمار مكتبة تحميل fluent_syntax
```

أو من داخل مشروعك:

```apl
استورد fluent
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fluent`، فلازم تكون متسطبة:

```
pip install fluent.syntax
```

## الكلمات اللي بتضيفها

**136 عنصراً عربياً** (الدوال: 133، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلوينت_سينتاكس_است_أساس_كومينت` | `fluent.syntax.ast.BaseComment` | دالة |
| `فلوينت_سينتاكس_است_أساس_نود` | `fluent.syntax.ast.BaseNode` | دالة |
| `فلوينت_سينتاكس_است_أساس_نود_إلى_جسون` | `fluent.syntax.ast.BaseNode.to_json` | دالة |
| `فلوينت_سينتاكس_است_أساس_نود_كلون` | `fluent.syntax.ast.BaseNode.clone` | دالة |
| `فلوينت_سينتاكس_است_أساس_نود_يكوالس` | `fluent.syntax.ast.BaseNode.equals` | دالة |
| `فلوينت_سينتاكس_است_إلى_جسون` | `fluent.syntax.ast.to_json` | دالة |
| `فلوينت_سينتاكس_است_اتريبوت` | `fluent.syntax.ast.Attribute` | دالة |
| `فلوينت_سينتاكس_است_استدعاء_ارجومينتس` | `fluent.syntax.ast.CallArguments` | دالة |
| `فلوينت_سينتاكس_است_انوتاتيون` | `fluent.syntax.ast.Annotation` | دالة |
| `فلوينت_سينتاكس_است_باتيرن` | `fluent.syntax.ast.Pattern` | دالة |
| `فلوينت_سينتاكس_است_باتيرن_يليمينت` | `fluent.syntax.ast.PatternElement` | دالة |
| `فلوينت_سينتاكس_است_بلاسيبل` | `fluent.syntax.ast.Placeable` | دالة |
| `فلوينت_سينتاكس_است_تيرم` | `fluent.syntax.ast.Term` | دالة |
| `فلوينت_سينتاكس_است_تيرم_ريفيرينك` | `fluent.syntax.ast.TermReference` | دالة |
| `فلوينت_سينتاكس_است_جمّع_كومينت` | `fluent.syntax.ast.GroupComment` | دالة |
| `فلوينت_سينتاكس_است_جونك` | `fluent.syntax.ast.Junk` | دالة |
| `فلوينت_سينتاكس_است_جونك_أضف_انوتاتيون` | `fluent.syntax.ast.Junk.add_annotation` | دالة |
| `فلوينت_سينتاكس_است_رقم_ليتيرال` | `fluent.syntax.ast.NumberLiteral` | دالة |
| `فلوينت_سينتاكس_است_رقم_ليتيرال_بارس` | `fluent.syntax.ast.NumberLiteral.parse` | دالة |
| `فلوينت_سينتاكس_است_ريساورك` | `fluent.syntax.ast.Resource` | دالة |
| `فلوينت_سينتاكس_است_ريساورك_كومينت` | `fluent.syntax.ast.ResourceComment` | دالة |
| `فلوينت_سينتاكس_است_سبان` | `fluent.syntax.ast.Span` | دالة |
| `فلوينت_سينتاكس_است_سكالارس_يكوال` | `fluent.syntax.ast.scalars_equal` | دالة |
| `فلوينت_سينتاكس_است_سيليكت_يكسبريسيون` | `fluent.syntax.ast.SelectExpression` | دالة |
| `فلوينت_سينتاكس_است_سينتاكس_نود` | `fluent.syntax.ast.SyntaxNode` | دالة |
| `فلوينت_سينتاكس_است_سينتاكس_نود_أضف_سبان` | `fluent.syntax.ast.SyntaxNode.add_span` | دالة |
| `فلوينت_سينتاكس_است_فاريابل_ريفيرينك` | `fluent.syntax.ast.VariableReference` | دالة |
| `فلوينت_سينتاكس_است_فاريانت` | `fluent.syntax.ast.Variant` | دالة |
| `فلوينت_سينتاكس_است_فروم_جسون` | `fluent.syntax.ast.from_json` | دالة |
| `فلوينت_سينتاكس_است_فونكتيون_ريفيرينك` | `fluent.syntax.ast.FunctionReference` | دالة |
| `فلوينت_سينتاكس_است_كومينت` | `fluent.syntax.ast.Comment` | دالة |
| `فلوينت_سينتاكس_است_ليتيرال` | `fluent.syntax.ast.Literal` | دالة |
| `فلوينت_سينتاكس_است_ليتيرال_بارس` | `fluent.syntax.ast.Literal.parse` | دالة |
| `فلوينت_سينتاكس_است_ميساج` | `fluent.syntax.ast.Message` | دالة |
| `فلوينت_سينتاكس_است_ميساج_ريفيرينك` | `fluent.syntax.ast.MessageReference` | دالة |
| `فلوينت_سينتاكس_است_ناميد_ارجومينت` | `fluent.syntax.ast.NamedArgument` | دالة |
| `فلوينت_سينتاكس_است_نص_ليتيرال` | `fluent.syntax.ast.StringLiteral` | دالة |
| `فلوينت_سينتاكس_است_نص_ليتيرال_بارس` | `fluent.syntax.ast.StringLiteral.parse` | دالة |
| `فلوينت_سينتاكس_است_نص_يليمينت` | `fluent.syntax.ast.TextElement` | دالة |
| `فلوينت_سينتاكس_است_يدينتيفير` | `fluent.syntax.ast.Identifier` | دالة |
| `فلوينت_سينتاكس_است_يكسبريسيون` | `fluent.syntax.ast.Expression` | دالة |
| `فلوينت_سينتاكس_است_ينتري` | `fluent.syntax.ast.Entry` | دالة |
| `فلوينت_سينتاكس_بارس` | `fluent.syntax.parse` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير` | `fluent.syntax.parser.FluentParser` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_بارس` | `fluent.syntax.parser.FluentParser.parse` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_بارس_ينتري` | `fluent.syntax.parser.FluentParser.parse_entry` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_اتريبوت` | `fluent.syntax.parser.FluentParser.get_attribute` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_اتريبوتيس` | `fluent.syntax.parser.FluentParser.get_attributes` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_استدعاء_ارجومينت` | `fluent.syntax.parser.FluentParser.get_call_argument` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_استدعاء_ارجومينتس` | `fluent.syntax.parser.FluentParser.get_call_arguments` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_باتيرن` | `fluent.syntax.parser.FluentParser.get_pattern` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_بلاسيبل` | `fluent.syntax.parser.FluentParser.get_placeable` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_تيرم` | `fluent.syntax.parser.FluentParser.get_term` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ديجيتس` | `fluent.syntax.parser.FluentParser.get_digits` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_رقم` | `fluent.syntax.parser.FluentParser.get_number` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_فاريانت` | `fluent.syntax.parser.FluentParser.get_variant` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_فاريانت_مفتاح` | `fluent.syntax.parser.FluentParser.get_variant_key` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_فاريانتس` | `fluent.syntax.parser.FluentParser.get_variants` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_كومينت` | `fluent.syntax.parser.FluentParser.get_comment` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ليتيرال` | `fluent.syntax.parser.FluentParser.get_literal` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ميساج` | `fluent.syntax.parser.FluentParser.get_message` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_نص` | `fluent.syntax.parser.FluentParser.get_string` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_نص_يليمينت` | `fluent.syntax.parser.FluentParser.get_text_element` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ونيكود_يسكاب_تسلسل` | `fluent.syntax.parser.FluentParser.get_unicode_escape_sequence` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_يدينتيفير` | `fluent.syntax.parser.FluentParser.get_identifier` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_يسكاب_تسلسل` | `fluent.syntax.parser.FluentParser.get_escape_sequence` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_يكسبريسيون` | `fluent.syntax.parser.FluentParser.get_expression` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ينتري` | `fluent.syntax.parser.FluentParser.get_entry` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ينتري_ور_جونك` | `fluent.syntax.parser.FluentParser.get_entry_or_junk` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_جلب_ينلين_يكسبريسيون` | `fluent.syntax.parser.FluentParser.get_inline_expression` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_ديدينت` | `fluent.syntax.parser.FluentParser.dedent` | دالة |
| `فلوينت_سينتاكس_بارسير_فلوينت_بارسير_ميب_جلب_باتيرن` | `fluent.syntax.parser.FluentParser.maybe_get_pattern` | دالة |
| `فلوينت_سينتاكس_بارسير_ويث_سبان` | `fluent.syntax.parser.with_span` | دالة |
| `فلوينت_سينتاكس_تدفق_بارسير_تدفق` | `fluent.syntax.stream.ParserStream` | دالة |
| `فلوينت_سينتاكس_تدفق_بارسير_تدفق_اطّلع` | `fluent.syntax.stream.ParserStream.peek` | دالة |
| `فلوينت_سينتاكس_تدفق_بارسير_تدفق_التالي` | `fluent.syntax.stream.ParserStream.next` | دالة |
| `فلوينت_سينتاكس_تدفق_بارسير_تدفق_جلب` | `fluent.syntax.stream.ParserStream.get` | دالة |
| `فلوينت_سينتاكس_تدفق_بارسير_تدفق_حرف_عند` | `fluent.syntax.stream.ParserStream.char_at` | دالة |
| `فلوينت_سينتاكس_تدفق_بارسير_تدفق_ريسيت_اطّلع` | `fluent.syntax.stream.ParserStream.reset_peek` | دالة |
| `فلوينت_سينتاكس_تدفق_بارسير_تدفق_سكيب_إلى_اطّلع` | `fluent.syntax.stream.ParserStream.skip_to_peek` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق` | `fluent.syntax.stream.FluentParserStream` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_اطّلع_بلانك` | `fluent.syntax.stream.FluentParserStream.peek_blank` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_اطّلع_بلانك_بلوك` | `fluent.syntax.stream.FluentParserStream.peek_blank_block` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_اطّلع_بلانك_ينلين` | `fluent.syntax.stream.FluentParserStream.peek_blank_inline` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_خذ_حرف` | `fluent.syntax.stream.FluentParserStream.take_char` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_خذ_ديجيت` | `fluent.syntax.stream.FluentParserStream.take_digit` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_خذ_هيكس_ديجيت` | `fluent.syntax.stream.FluentParserStream.take_hex_digit` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_خذ_يد_بدء` | `fluent.syntax.stream.FluentParserStream.take_id_start` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_خذ_يد_حرف` | `fluent.syntax.stream.FluentParserStream.take_id_char` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_سكيب_إلى_التالي_ينتري_بدء` | `fluent.syntax.stream.FluentParserStream.skip_to_next_entry_start` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_سكيب_بلانك` | `fluent.syntax.stream.FluentParserStream.skip_blank` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_سكيب_بلانك_بلوك` | `fluent.syntax.stream.FluentParserStream.skip_blank_block` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_سكيب_بلانك_ينلين` | `fluent.syntax.stream.FluentParserStream.skip_blank_inline` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_اتريبوت_بدء` | `fluent.syntax.stream.FluentParserStream.is_attribute_start` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_التالي_سطر_كومينت` | `fluent.syntax.stream.FluentParserStream.is_next_line_comment` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_حرف_باتيرن_كونتينواتيون` | `fluent.syntax.stream.FluentParserStream.is_char_pattern_continuation` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_حرف_يد_بدء` | `fluent.syntax.stream.FluentParserStream.is_char_id_start` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_رقم_بدء` | `fluent.syntax.stream.FluentParserStream.is_number_start` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_فاريانت_بدء` | `fluent.syntax.stream.FluentParserStream.is_variant_start` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_قيمة_بدء` | `fluent.syntax.stream.FluentParserStream.is_value_start` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_قيمة_كونتينواتيون` | `fluent.syntax.stream.FluentParserStream.is_value_continuation` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_هل_يدينتيفير_بدء` | `fluent.syntax.stream.FluentParserStream.is_identifier_start` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_يكسبيكت_حرف` | `fluent.syntax.stream.FluentParserStream.expect_char` | دالة |
| `فلوينت_سينتاكس_تدفق_فلوينت_بارسير_تدفق_يكسبيكت_سطر_نهاية` | `fluent.syntax.stream.FluentParserStream.expect_line_end` | دالة |
| `فلوينت_سينتاكس_سيرياليز` | `fluent.syntax.serialize` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_اتريبوت` | `fluent.syntax.serializer.serialize_attribute` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_استدعاء_ارجومينتس` | `fluent.syntax.serializer.serialize_call_arguments` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_باتيرن` | `fluent.syntax.serializer.serialize_pattern` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_بلاسيبل` | `fluent.syntax.serializer.serialize_placeable` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_تيرم` | `fluent.syntax.serializer.serialize_term` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_جونك` | `fluent.syntax.serializer.serialize_junk` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_فاريانت` | `fluent.syntax.serializer.serialize_variant` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_فاريانت_مفتاح` | `fluent.syntax.serializer.serialize_variant_key` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_كومينت` | `fluent.syntax.serializer.serialize_comment` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_ميساج` | `fluent.syntax.serializer.serialize_message` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_ناميد_ارجومينت` | `fluent.syntax.serializer.serialize_named_argument` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_يكسبريسيون` | `fluent.syntax.serializer.serialize_expression` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_سيرياليز_يليمينت` | `fluent.syntax.serializer.serialize_element` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_شاولد_بدء_عند_جديد_سطر` | `fluent.syntax.serializer.should_start_on_new_line` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_فلوينت_سيرياليزير` | `fluent.syntax.serializer.FluentSerializer` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_فلوينت_سيرياليزير_سيرياليز` | `fluent.syntax.serializer.FluentSerializer.serialize` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_فلوينت_سيرياليزير_سيرياليز_ينتري` | `fluent.syntax.serializer.FluentSerializer.serialize_entry` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_هل_سيليكت_يكسبر` | `fluent.syntax.serializer.is_select_expr` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_يندينت_يكسيبت_أول_سطر` | `fluent.syntax.serializer.indent_except_first_line` | دالة |
| `فلوينت_سينتاكس_سيرياليزير_ينكلوديس_جديد_سطر` | `fluent.syntax.serializer.includes_new_line` | دالة |
| `فلوينت_سينتاكس_فيسيتور_ترانسفورمير` | `fluent.syntax.visitor.Transformer` | دالة |
| `فلوينت_سينتاكس_فيسيتور_ترانسفورمير_جينيريك_فيسيت` | `fluent.syntax.visitor.Transformer.generic_visit` | دالة |
| `فلوينت_سينتاكس_فيسيتور_ترانسفورمير_فيسيت` | `fluent.syntax.visitor.Transformer.visit` | دالة |
| `فلوينت_سينتاكس_فيسيتور_فيسيتور` | `fluent.syntax.visitor.Visitor` | دالة |
| `فلوينت_سينتاكس_فيسيتور_فيسيتور_جينيريك_فيسيت` | `fluent.syntax.visitor.Visitor.generic_visit` | دالة |
| `فلوينت_سينتاكس_فيسيتور_فيسيتور_فيسيت` | `fluent.syntax.visitor.Visitor.visit` | دالة |
| `فلوينت_سينتاكس_يرورس_بارس_خطأ` | `fluent.syntax.errors.ParseError` | دالة |
| `فلوينت_سينتاكس_يرورس_جلب_خطأ_ميساج` | `fluent.syntax.errors.get_error_message` | دالة |
| `فلوينت_سينتاكس_بارسير_EOL` | `fluent.syntax.parser.EOL` | ثابت |
| `فلوينت_سينتاكس_تدفق_EOL` | `fluent.syntax.stream.EOL` | ثابت |
| `فلوينت_سينتاكس_سيرياليزير_فلوينت_سيرياليزير_HAS_ينتريس` | `fluent.syntax.serializer.FluentSerializer.HAS_ENTRIES` | ثابت |
