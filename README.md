Last updated: 2026-12-05

# مكتبة ibm_db_sa للغة APL

مكتبة ibm_db_sa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ibm_db_sa`.

## التثبيت

```
عمار مكتبة تحميل ibm_db_sa
```

أو من داخل مشروعك:

```apl
استورد ibm_db_sa
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ibm_db_sa`، فلازم تكون متسطبة:

```
pip install ibm_db_sa
```

## الكلمات اللي بتضيفها

**189 عنصراً عربياً** (الدوال: 181، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يبم_دب_سا_أساس_DB_2_DDL_كومبيلير` | `ibm_db_sa.base.DB2DDLCompiler` | دالة |
| `يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_إنشاء_تابل_كونسترينتس` | `ibm_db_sa.base.DB2DDLCompiler.create_table_constraints` | دالة |
| `يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_جلب_سيرفير_فيرسيون_معلومات` | `ibm_db_sa.base.DB2DDLCompiler.get_server_version_info` | دالة |
| `يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_جلب_كولومن_سبيسيفيكاتيون` | `ibm_db_sa.base.DB2DDLCompiler.get_column_specification` | دالة |
| `يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_ديفين_كونسترينت_كاسكاديس` | `ibm_db_sa.base.DB2DDLCompiler.define_constraint_cascades` | دالة |
| `يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_فيسيت_أسقط_كونسترينت` | `ibm_db_sa.base.DB2DDLCompiler.visit_drop_constraint` | دالة |
| `يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_فيسيت_أضف_كونسترينت` | `ibm_db_sa.base.DB2DDLCompiler.visit_add_constraint` | دالة |
| `يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_فيسيت_إنشاء_تابل_اس` | `ibm_db_sa.base.DB2DDLCompiler.visit_create_table_as` | دالة |
| `يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_فيسيت_إنشاء_فهرس` | `ibm_db_sa.base.DB2DDLCompiler.visit_create_index` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت` | `ibm_db_sa.base.DB2Dialect` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_بريماري_مفاتيح` | `ibm_db_sa.base.DB2Dialect.get_primary_keys` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_بك_كونسترينت` | `ibm_db_sa.base.DB2Dialect.get_pk_constraint` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_تابل_كومينت` | `ibm_db_sa.base.DB2Dialect.get_table_comment` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_تابل_ناميس` | `ibm_db_sa.base.DB2Dialect.get_table_names` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_تسلسل_ناميس` | `ibm_db_sa.base.DB2Dialect.get_sequence_names` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_تشيك_كونسترينتس` | `ibm_db_sa.base.DB2Dialect.get_check_constraints` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_ستشيما_ناميس` | `ibm_db_sa.base.DB2Dialect.get_schema_names` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_عرض_ديفينيتيون` | `ibm_db_sa.base.DB2Dialect.get_view_definition` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_عرض_ناميس` | `ibm_db_sa.base.DB2Dialect.get_view_names` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_فريد_كونسترينتس` | `ibm_db_sa.base.DB2Dialect.get_unique_constraints` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_فوريجن_مفاتيح` | `ibm_db_sa.base.DB2Dialect.get_foreign_keys` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_كولومنس` | `ibm_db_sa.base.DB2Dialect.get_columns` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_ينديكسيس` | `ibm_db_sa.base.DB2Dialect.get_indexes` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_جلب_ينكومينج_فوريجن_مفاتيح` | `ibm_db_sa.base.DB2Dialect.get_incoming_foreign_keys` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_دينورماليز_اسم` | `ibm_db_sa.base.DB2Dialect.denormalize_name` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_نورماليز_اسم` | `ibm_db_sa.base.DB2Dialect.normalize_name` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_يملك_تابل` | `ibm_db_sa.base.DB2Dialect.has_table` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_يملك_تسلسل` | `ibm_db_sa.base.DB2Dialect.has_sequence` | دالة |
| `يبم_دب_سا_أساس_DB_2_دياليكت_ينيتياليز` | `ibm_db_sa.base.DB2Dialect.initialize` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير` | `ibm_db_sa.base.DB2Compiler` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_افتراضي_فروم` | `ibm_db_sa.base.DB2Compiler.default_from` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_جلب_سيليكت_بريكولومنس` | `ibm_db_sa.base.DB2Compiler.get_select_precolumns` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_جلب_كت_بريمبل` | `ibm_db_sa.base.DB2Compiler.get_cte_preamble` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_حد_كلاوس` | `ibm_db_sa.base.DB2Compiler.limit_clause` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_ريندير_ليتيرال_قيمة` | `ibm_db_sa.base.DB2Compiler.render_literal_value` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فور_حدّث_كلاوس` | `ibm_db_sa.base.DB2Compiler.for_update_clause` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_اربط` | `ibm_db_sa.base.DB2Compiler.visit_join` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_بيندبارام` | `ibm_db_sa.base.DB2Compiler.visit_bindparam` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_ترويديف_بيناري` | `ibm_db_sa.base.DB2Compiler.visit_truediv_binary` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_تسلسل` | `ibm_db_sa.base.DB2Compiler.visit_sequence` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_رولباك_إلى_سافيبوينت` | `ibm_db_sa.base.DB2Compiler.visit_rollback_to_savepoint` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_ريليس_سافيبوينت` | `ibm_db_sa.base.DB2Compiler.visit_release_savepoint` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_سافيبوينت` | `ibm_db_sa.base.DB2Compiler.visit_savepoint` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_سيليكت` | `ibm_db_sa.base.DB2Compiler.visit_select` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_فرام_كلاوس` | `ibm_db_sa.base.DB2Compiler.visit_frame_clause` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_فلورديف_بيناري` | `ibm_db_sa.base.DB2Compiler.visit_floordiv_binary` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_فونكتيون` | `ibm_db_sa.base.DB2Compiler.visit_function` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_كاست` | `ibm_db_sa.base.DB2Compiler.visit_cast` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_مود_بيناري` | `ibm_db_sa.base.DB2Compiler.visit_mod_binary` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_نو_فونك` | `ibm_db_sa.base.DB2Compiler.visit_now_func` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_وناري` | `ibm_db_sa.base.DB2Compiler.visit_unary` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_يمبتي_ضبط_وب_يكسبر` | `ibm_db_sa.base.DB2Compiler.visit_empty_set_op_expr` | دالة |
| `يبم_دب_سا_أساس_DB_2_كومبيلير_ليتيرال_بيندس_علم_فروم_كو` | `ibm_db_sa.base.DB2Compiler.literalBindsFlagFrom_kw` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير` | `ibm_db_sa.base.DB2TypeCompiler` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_BLOB` | `ibm_db_sa.base.DB2TypeCompiler.visit_BLOB` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_CHAR` | `ibm_db_sa.base.DB2TypeCompiler.visit_CHAR` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_CLOB` | `ibm_db_sa.base.DB2TypeCompiler.visit_CLOB` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_DATE` | `ibm_db_sa.base.DB2TypeCompiler.visit_DATE` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_FLOAT` | `ibm_db_sa.base.DB2TypeCompiler.visit_FLOAT` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_INT` | `ibm_db_sa.base.DB2TypeCompiler.visit_INT` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_TEXT` | `ibm_db_sa.base.DB2TypeCompiler.visit_TEXT` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_TIME` | `ibm_db_sa.base.DB2TypeCompiler.visit_TIME` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_XML` | `ibm_db_sa.base.DB2TypeCompiler.visit_XML` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_بولين` | `ibm_db_sa.base.DB2TypeCompiler.visit_BOOLEAN` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_بولين_2` | `ibm_db_sa.base.DB2TypeCompiler.visit_boolean` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_بيجينت` | `ibm_db_sa.base.DB2TypeCompiler.visit_BIGINT` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_تاريخ` | `ibm_db_sa.base.DB2TypeCompiler.visit_date` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_تاريخ_ووقت` | `ibm_db_sa.base.DB2TypeCompiler.visit_DATETIME` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_تاريخ_ووقت_2` | `ibm_db_sa.base.DB2TypeCompiler.visit_datetime` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_تيميستامب` | `ibm_db_sa.base.DB2TypeCompiler.visit_TIMESTAMP` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_جرافيك` | `ibm_db_sa.base.DB2TypeCompiler.visit_GRAPHIC` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_داوبل` | `ibm_db_sa.base.DB2TypeCompiler.visit_DOUBLE` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_دبكلوب` | `ibm_db_sa.base.DB2TypeCompiler.visit_DBCLOB` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_ديسيمال` | `ibm_db_sa.base.DB2TypeCompiler.visit_DECIMAL` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_ديكفلوت` | `ibm_db_sa.base.DB2TypeCompiler.visit_DECFLOAT` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_سمالينت` | `ibm_db_sa.base.DB2TypeCompiler.visit_SMALLINT` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_عشري` | `ibm_db_sa.base.DB2TypeCompiler.visit_float` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_فارتشار` | `ibm_db_sa.base.DB2TypeCompiler.visit_VARCHAR` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_فارجرافيك` | `ibm_db_sa.base.DB2TypeCompiler.visit_VARGRAPHIC` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_لارج_بيناري` | `ibm_db_sa.base.DB2TypeCompiler.visit_large_binary` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_لونجفارتشار` | `ibm_db_sa.base.DB2TypeCompiler.visit_LONGVARCHAR` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_لونجفارجرافيك` | `ibm_db_sa.base.DB2TypeCompiler.visit_LONGVARGRAPHIC` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_نص` | `ibm_db_sa.base.DB2TypeCompiler.visit_string` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_نوميريك` | `ibm_db_sa.base.DB2TypeCompiler.visit_numeric` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_وقت` | `ibm_db_sa.base.DB2TypeCompiler.visit_time` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_ونيكود` | `ibm_db_sa.base.DB2TypeCompiler.visit_unicode` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_ونيكود_نص` | `ibm_db_sa.base.DB2TypeCompiler.visit_unicode_text` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_ينتيجير` | `ibm_db_sa.base.DB2TypeCompiler.visit_integer` | دالة |
| `يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_ينوم` | `ibm_db_sa.base.DB2TypeCompiler.visit_enum` | دالة |
| `يبم_دب_سا_أساس_DB_2_يدينتيفير_بريبارير` | `ibm_db_sa.base.DB2IdentifierPreparer` | دالة |
| `يبم_دب_سا_أساس_DB_2_يدينتيفير_بريبارير_كوت_يدينتيفير` | `ibm_db_sa.base.DB2IdentifierPreparer.quote_identifier` | دالة |
| `يبم_دب_سا_أساس_DB_2_يكسيكوتيون_كونتيكست` | `ibm_db_sa.base.DB2ExecutionContext` | دالة |
| `يبم_دب_سا_أساس_DB_2_يكسيكوتيون_كونتيكست_فير_تسلسل` | `ibm_db_sa.base.DB2ExecutionContext.fire_sequence` | دالة |
| `يبم_دب_سا_أساس_XML` | `ibm_db_sa.base.XML` | دالة |
| `يبم_دب_سا_أساس_بولين` | `ibm_db_sa.base.BOOLEAN` | دالة |
| `يبم_دب_سا_أساس_جرافيك` | `ibm_db_sa.base.GRAPHIC` | دالة |
| `يبم_دب_سا_أساس_داوبل` | `ibm_db_sa.base.DOUBLE` | دالة |
| `يبم_دب_سا_أساس_دبكلوب` | `ibm_db_sa.base.DBCLOB` | دالة |
| `يبم_دب_سا_أساس_ديكفلوت` | `ibm_db_sa.base.DECFLOAT` | دالة |
| `يبم_دب_سا_أساس_ديكفلوت_بيند_بروسيسور` | `ibm_db_sa.base.DECFLOAT.bind_processor` | دالة |
| `يبم_دب_سا_أساس_ديكفلوت_نتيجة_بروسيسور` | `ibm_db_sa.base.DECFLOAT.result_processor` | دالة |
| `يبم_دب_سا_أساس_فارجرافيك` | `ibm_db_sa.base.VARGRAPHIC` | دالة |
| `يبم_دب_سا_أساس_لونجفارتشار` | `ibm_db_sa.base.LONGVARCHAR` | دالة |
| `يبم_دب_سا_أساس_لونجفارجرافيك` | `ibm_db_sa.base.LONGVARGRAPHIC` | دالة |
| `يبم_دب_سا_بيودبك_AS_400_دياليكت_بيودبك` | `ibm_db_sa.pyodbc.AS400Dialect_pyodbc` | دالة |
| `يبم_دب_سا_بيودبك_AS_400_دياليكت_بيودبك_إنشاء_كونيكت_ارجس` | `ibm_db_sa.pyodbc.AS400Dialect_pyodbc.create_connect_args` | دالة |
| `يبم_دب_سا_بيودبك_DB_2_دياليكت_بيودبك` | `ibm_db_sa.pyodbc.DB2Dialect_pyodbc` | دالة |
| `يبم_دب_سا_بيودبك_DB_2_دياليكت_بيودبك_إنشاء_كونيكت_ارجس` | `ibm_db_sa.pyodbc.DB2Dialect_pyodbc.create_connect_args` | دالة |
| `يبم_دب_سا_بيودبك_DB_2_يكسيكوتيون_كونتيكست_بيودبك` | `ibm_db_sa.pyodbc.DB2ExecutionContext_pyodbc` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور` | `ibm_db_sa.reflection.AS400Reflector` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_بريماري_مفاتيح` | `ibm_db_sa.reflection.AS400Reflector.get_primary_keys` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_بك_كونسترينت` | `ibm_db_sa.reflection.AS400Reflector.get_pk_constraint` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_تابل_كومينت` | `ibm_db_sa.reflection.AS400Reflector.get_table_comment` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_تابل_ناميس` | `ibm_db_sa.reflection.AS400Reflector.get_table_names` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_تسلسل_ناميس` | `ibm_db_sa.reflection.AS400Reflector.get_sequence_names` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_ستشيما_ناميس` | `ibm_db_sa.reflection.AS400Reflector.get_schema_names` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_عرض_ديفينيتيون` | `ibm_db_sa.reflection.AS400Reflector.get_view_definition` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_عرض_ناميس` | `ibm_db_sa.reflection.AS400Reflector.get_view_names` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_فريد_كونسترينتس` | `ibm_db_sa.reflection.AS400Reflector.get_unique_constraints` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_فوريجن_مفاتيح` | `ibm_db_sa.reflection.AS400Reflector.get_foreign_keys` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_كولومنس` | `ibm_db_sa.reflection.AS400Reflector.get_columns` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_ينديكسيس` | `ibm_db_sa.reflection.AS400Reflector.get_indexes` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_يملك_تابل` | `ibm_db_sa.reflection.AS400Reflector.has_table` | دالة |
| `يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_يملك_تسلسل` | `ibm_db_sa.reflection.AS400Reflector.has_sequence` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور` | `ibm_db_sa.reflection.DB2Reflector` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_بريماري_مفاتيح` | `ibm_db_sa.reflection.DB2Reflector.get_primary_keys` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_بك_كونسترينت` | `ibm_db_sa.reflection.DB2Reflector.get_pk_constraint` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_تابل_كومينت` | `ibm_db_sa.reflection.DB2Reflector.get_table_comment` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_تابل_ناميس` | `ibm_db_sa.reflection.DB2Reflector.get_table_names` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_تسلسل_ناميس` | `ibm_db_sa.reflection.DB2Reflector.get_sequence_names` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_تشيك_كونسترينتس` | `ibm_db_sa.reflection.DB2Reflector.get_check_constraints` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_ستشيما_ناميس` | `ibm_db_sa.reflection.DB2Reflector.get_schema_names` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_عرض_ديفينيتيون` | `ibm_db_sa.reflection.DB2Reflector.get_view_definition` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_عرض_ناميس` | `ibm_db_sa.reflection.DB2Reflector.get_view_names` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_فريد_كونسترينتس` | `ibm_db_sa.reflection.DB2Reflector.get_unique_constraints` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_فوريجن_مفاتيح` | `ibm_db_sa.reflection.DB2Reflector.get_foreign_keys` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_كولومنس` | `ibm_db_sa.reflection.DB2Reflector.get_columns` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_ينديكسيس` | `ibm_db_sa.reflection.DB2Reflector.get_indexes` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_ينكومينج_فوريجن_مفاتيح` | `ibm_db_sa.reflection.DB2Reflector.get_incoming_foreign_keys` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_يملك_تابل` | `ibm_db_sa.reflection.DB2Reflector.has_table` | دالة |
| `يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_يملك_تسلسل` | `ibm_db_sa.reflection.DB2Reflector.has_sequence` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور` | `ibm_db_sa.reflection.OS390Reflector` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_بريماري_مفاتيح` | `ibm_db_sa.reflection.OS390Reflector.get_primary_keys` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_بك_كونسترينت` | `ibm_db_sa.reflection.OS390Reflector.get_pk_constraint` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_تابل_كومينت` | `ibm_db_sa.reflection.OS390Reflector.get_table_comment` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_تابل_ناميس` | `ibm_db_sa.reflection.OS390Reflector.get_table_names` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_تسلسل_ناميس` | `ibm_db_sa.reflection.OS390Reflector.get_sequence_names` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_ستشيما_ناميس` | `ibm_db_sa.reflection.OS390Reflector.get_schema_names` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_عرض_ديفينيتيون` | `ibm_db_sa.reflection.OS390Reflector.get_view_definition` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_عرض_ناميس` | `ibm_db_sa.reflection.OS390Reflector.get_view_names` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_فريد_كونسترينتس` | `ibm_db_sa.reflection.OS390Reflector.get_unique_constraints` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_فوريجن_مفاتيح` | `ibm_db_sa.reflection.OS390Reflector.get_foreign_keys` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_كولومنس` | `ibm_db_sa.reflection.OS390Reflector.get_columns` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_ينديكسيس` | `ibm_db_sa.reflection.OS390Reflector.get_indexes` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_ينكومينج_فوريجن_مفاتيح` | `ibm_db_sa.reflection.OS390Reflector.get_incoming_foreign_keys` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_يملك_تابل` | `ibm_db_sa.reflection.OS390Reflector.has_table` | دالة |
| `يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_يملك_تسلسل` | `ibm_db_sa.reflection.OS390Reflector.has_sequence` | دالة |
| `يبم_دب_سا_ريفليكتيون_أساس_ريفليكتور` | `ibm_db_sa.reflection.BaseReflector` | دالة |
| `يبم_دب_سا_ريفليكتيون_أساس_ريفليكتور_دينورماليز_اسم` | `ibm_db_sa.reflection.BaseReflector.denormalize_name` | دالة |
| `يبم_دب_سا_ريفليكتيون_أساس_ريفليكتور_نورماليز_اسم` | `ibm_db_sa.reflection.BaseReflector.normalize_name` | دالة |
| `يبم_دب_سا_ريفليكتيون_كويرك_ونيكود` | `ibm_db_sa.reflection.CoerceUnicode` | دالة |
| `يبم_دب_سا_ريفليكتيون_كويرك_ونيكود_بروسيس_بيند_بارام` | `ibm_db_sa.reflection.CoerceUnicode.process_bind_param` | دالة |
| `يبم_دب_سا_ريكويريمينتس_ريكويريمينتس` | `ibm_db_sa.requirements.Requirements` | دالة |
| `يبم_دب_سا_لوجير_سجل_ينتري_يكسيت` | `ibm_db_sa.logger.log_entry_exit` | دالة |
| `يبم_دب_سا_لوجير_كونفيجور_يبمدبسا_تسجيل` | `ibm_db_sa.logger.configure_ibmdbsa_logging` | دالة |
| `يبم_دب_سا_لوجير_ينيت_يبمدبسا_تسجيل` | `ibm_db_sa.logger.init_ibmdbsa_logging` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب` | `ibm_db_sa.ibm_db.DB2Dialect_ibm_db` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_إنشاء_كونيكت_ارجس` | `ibm_db_sa.ibm_db.DB2Dialect_ibm_db.create_connect_args` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_جلب_يسولاتيون_ليفيل` | `ibm_db_sa.ibm_db.DB2Dialect_ibm_db.get_isolation_level` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_دو_أغلق` | `ibm_db_sa.ibm_db.DB2Dialect_ibm_db.do_close` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_دو_يكسيكوت` | `ibm_db_sa.ibm_db.DB2Dialect_ibm_db.do_execute` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_دو_يكسيكوتيماني` | `ibm_db_sa.ibm_db.DB2Dialect_ibm_db.do_executemany` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_ريسيت_يسولاتيون_ليفيل` | `ibm_db_sa.ibm_db.DB2Dialect_ibm_db.reset_isolation_level` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_ضبط_يسولاتيون_ليفيل` | `ibm_db_sa.ibm_db.DB2Dialect_ibm_db.set_isolation_level` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_هل_ديسكونيكت` | `ibm_db_sa.ibm_db.DB2Dialect_ibm_db.is_disconnect` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_يمبورت_دبابي` | `ibm_db_sa.ibm_db.DB2Dialect_ibm_db.import_dbapi` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_يكسيكوتيون_كونتيكست_يبم_دب` | `ibm_db_sa.ibm_db.DB2ExecutionContext_ibm_db` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_يكسيكوتيون_كونتيكست_يبم_دب_بر_يكسيك` | `ibm_db_sa.ibm_db.DB2ExecutionContext_ibm_db.pre_exec` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_يكسيكوتيون_كونتيكست_يبم_دب_جلب_لاسترويد` | `ibm_db_sa.ibm_db.DB2ExecutionContext_ibm_db.get_lastrowid` | دالة |
| `يبم_دب_سا_يبم_دب_DB_2_يكسيكوتيون_كونتيكست_يبم_دب_جلب_نتيجة_بروكسي` | `ibm_db_sa.ibm_db.DB2ExecutionContext_ibm_db.get_result_proxy` | دالة |
| `يبم_دب_سا_يبم_دب_اس_400_AS_400_دياليكت` | `ibm_db_sa.ibm_db_as400.AS400Dialect` | دالة |
| `يبم_دب_سا_أساس_SA_فيرسيون_STR` | `ibm_db_sa.base.SA_VERSION_STR` | ثابت |
| `يبم_دب_سا_يبم_دب_SA_فيرسيون_STR` | `ibm_db_sa.ibm_db.SA_VERSION_STR` | ثابت |
| `يبم_دب_سا_يبم_دب_SQL_ATTR_TXN_يسولاتيون` | `ibm_db_sa.ibm_db.SQL_ATTR_TXN_ISOLATION` | ثابت |
| `يبم_دب_سا_يبم_دب_SQL_TXN_READ_كوميتيد` | `ibm_db_sa.ibm_db.SQL_TXN_READ_COMMITTED` | ثابت |
| `يبم_دب_سا_يبم_دب_SQL_TXN_READ_ونكوميتيد` | `ibm_db_sa.ibm_db.SQL_TXN_READ_UNCOMMITTED` | ثابت |
| `يبم_دب_سا_يبم_دب_SQL_TXN_ريبيتابل_READ` | `ibm_db_sa.ibm_db.SQL_TXN_REPEATABLE_READ` | ثابت |
| `يبم_دب_سا_يبم_دب_SQL_TXN_سيرياليزابل` | `ibm_db_sa.ibm_db.SQL_TXN_SERIALIZABLE` | ثابت |
| `يبم_دب_سا_يبم_دب_اس_400_SA_فيرسيون_STR` | `ibm_db_sa.ibm_db_as400.SA_VERSION_STR` | ثابت |
