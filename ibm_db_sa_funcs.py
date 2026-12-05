"""مولّد تلقائياً — مكتبة ibm_db_sa لـ APL.

مكتبة ibm_db_sa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ibm_db_sa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IBM_DB_SA_FUNCS = {
    "يبم_دب_سا_أساس_DB_2_DDL_كومبيلير": "ibm_db_sa.base.DB2DDLCompiler",
    "يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_إنشاء_تابل_كونسترينتس": "ibm_db_sa.base.DB2DDLCompiler.create_table_constraints",
    "يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_جلب_سيرفير_فيرسيون_معلومات": "ibm_db_sa.base.DB2DDLCompiler.get_server_version_info",
    "يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_جلب_كولومن_سبيسيفيكاتيون": "ibm_db_sa.base.DB2DDLCompiler.get_column_specification",
    "يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_ديفين_كونسترينت_كاسكاديس": "ibm_db_sa.base.DB2DDLCompiler.define_constraint_cascades",
    "يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_فيسيت_أسقط_كونسترينت": "ibm_db_sa.base.DB2DDLCompiler.visit_drop_constraint",
    "يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_فيسيت_أضف_كونسترينت": "ibm_db_sa.base.DB2DDLCompiler.visit_add_constraint",
    "يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_فيسيت_إنشاء_تابل_اس": "ibm_db_sa.base.DB2DDLCompiler.visit_create_table_as",
    "يبم_دب_سا_أساس_DB_2_DDL_كومبيلير_فيسيت_إنشاء_فهرس": "ibm_db_sa.base.DB2DDLCompiler.visit_create_index",
    "يبم_دب_سا_أساس_DB_2_دياليكت": "ibm_db_sa.base.DB2Dialect",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_بريماري_مفاتيح": "ibm_db_sa.base.DB2Dialect.get_primary_keys",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_بك_كونسترينت": "ibm_db_sa.base.DB2Dialect.get_pk_constraint",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_تابل_كومينت": "ibm_db_sa.base.DB2Dialect.get_table_comment",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_تابل_ناميس": "ibm_db_sa.base.DB2Dialect.get_table_names",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_تسلسل_ناميس": "ibm_db_sa.base.DB2Dialect.get_sequence_names",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_تشيك_كونسترينتس": "ibm_db_sa.base.DB2Dialect.get_check_constraints",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_ستشيما_ناميس": "ibm_db_sa.base.DB2Dialect.get_schema_names",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_عرض_ديفينيتيون": "ibm_db_sa.base.DB2Dialect.get_view_definition",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_عرض_ناميس": "ibm_db_sa.base.DB2Dialect.get_view_names",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_فريد_كونسترينتس": "ibm_db_sa.base.DB2Dialect.get_unique_constraints",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_فوريجن_مفاتيح": "ibm_db_sa.base.DB2Dialect.get_foreign_keys",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_كولومنس": "ibm_db_sa.base.DB2Dialect.get_columns",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_ينديكسيس": "ibm_db_sa.base.DB2Dialect.get_indexes",
    "يبم_دب_سا_أساس_DB_2_دياليكت_جلب_ينكومينج_فوريجن_مفاتيح": "ibm_db_sa.base.DB2Dialect.get_incoming_foreign_keys",
    "يبم_دب_سا_أساس_DB_2_دياليكت_دينورماليز_اسم": "ibm_db_sa.base.DB2Dialect.denormalize_name",
    "يبم_دب_سا_أساس_DB_2_دياليكت_نورماليز_اسم": "ibm_db_sa.base.DB2Dialect.normalize_name",
    "يبم_دب_سا_أساس_DB_2_دياليكت_يملك_تابل": "ibm_db_sa.base.DB2Dialect.has_table",
    "يبم_دب_سا_أساس_DB_2_دياليكت_يملك_تسلسل": "ibm_db_sa.base.DB2Dialect.has_sequence",
    "يبم_دب_سا_أساس_DB_2_دياليكت_ينيتياليز": "ibm_db_sa.base.DB2Dialect.initialize",
    "يبم_دب_سا_أساس_DB_2_كومبيلير": "ibm_db_sa.base.DB2Compiler",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_افتراضي_فروم": "ibm_db_sa.base.DB2Compiler.default_from",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_جلب_سيليكت_بريكولومنس": "ibm_db_sa.base.DB2Compiler.get_select_precolumns",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_جلب_كت_بريمبل": "ibm_db_sa.base.DB2Compiler.get_cte_preamble",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_حد_كلاوس": "ibm_db_sa.base.DB2Compiler.limit_clause",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_ريندير_ليتيرال_قيمة": "ibm_db_sa.base.DB2Compiler.render_literal_value",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فور_حدّث_كلاوس": "ibm_db_sa.base.DB2Compiler.for_update_clause",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_اربط": "ibm_db_sa.base.DB2Compiler.visit_join",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_بيندبارام": "ibm_db_sa.base.DB2Compiler.visit_bindparam",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_ترويديف_بيناري": "ibm_db_sa.base.DB2Compiler.visit_truediv_binary",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_تسلسل": "ibm_db_sa.base.DB2Compiler.visit_sequence",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_رولباك_إلى_سافيبوينت": "ibm_db_sa.base.DB2Compiler.visit_rollback_to_savepoint",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_ريليس_سافيبوينت": "ibm_db_sa.base.DB2Compiler.visit_release_savepoint",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_سافيبوينت": "ibm_db_sa.base.DB2Compiler.visit_savepoint",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_سيليكت": "ibm_db_sa.base.DB2Compiler.visit_select",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_فرام_كلاوس": "ibm_db_sa.base.DB2Compiler.visit_frame_clause",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_فلورديف_بيناري": "ibm_db_sa.base.DB2Compiler.visit_floordiv_binary",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_فونكتيون": "ibm_db_sa.base.DB2Compiler.visit_function",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_كاست": "ibm_db_sa.base.DB2Compiler.visit_cast",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_مود_بيناري": "ibm_db_sa.base.DB2Compiler.visit_mod_binary",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_نو_فونك": "ibm_db_sa.base.DB2Compiler.visit_now_func",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_وناري": "ibm_db_sa.base.DB2Compiler.visit_unary",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_فيسيت_يمبتي_ضبط_وب_يكسبر": "ibm_db_sa.base.DB2Compiler.visit_empty_set_op_expr",
    "يبم_دب_سا_أساس_DB_2_كومبيلير_ليتيرال_بيندس_علم_فروم_كو": "ibm_db_sa.base.DB2Compiler.literalBindsFlagFrom_kw",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير": "ibm_db_sa.base.DB2TypeCompiler",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_BLOB": "ibm_db_sa.base.DB2TypeCompiler.visit_BLOB",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_CHAR": "ibm_db_sa.base.DB2TypeCompiler.visit_CHAR",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_CLOB": "ibm_db_sa.base.DB2TypeCompiler.visit_CLOB",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_DATE": "ibm_db_sa.base.DB2TypeCompiler.visit_DATE",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_FLOAT": "ibm_db_sa.base.DB2TypeCompiler.visit_FLOAT",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_INT": "ibm_db_sa.base.DB2TypeCompiler.visit_INT",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_TEXT": "ibm_db_sa.base.DB2TypeCompiler.visit_TEXT",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_TIME": "ibm_db_sa.base.DB2TypeCompiler.visit_TIME",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_XML": "ibm_db_sa.base.DB2TypeCompiler.visit_XML",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_بولين": "ibm_db_sa.base.DB2TypeCompiler.visit_BOOLEAN",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_بولين_2": "ibm_db_sa.base.DB2TypeCompiler.visit_boolean",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_بيجينت": "ibm_db_sa.base.DB2TypeCompiler.visit_BIGINT",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_تاريخ": "ibm_db_sa.base.DB2TypeCompiler.visit_date",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_تاريخ_ووقت": "ibm_db_sa.base.DB2TypeCompiler.visit_DATETIME",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_تاريخ_ووقت_2": "ibm_db_sa.base.DB2TypeCompiler.visit_datetime",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_تيميستامب": "ibm_db_sa.base.DB2TypeCompiler.visit_TIMESTAMP",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_جرافيك": "ibm_db_sa.base.DB2TypeCompiler.visit_GRAPHIC",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_داوبل": "ibm_db_sa.base.DB2TypeCompiler.visit_DOUBLE",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_دبكلوب": "ibm_db_sa.base.DB2TypeCompiler.visit_DBCLOB",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_ديسيمال": "ibm_db_sa.base.DB2TypeCompiler.visit_DECIMAL",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_ديكفلوت": "ibm_db_sa.base.DB2TypeCompiler.visit_DECFLOAT",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_سمالينت": "ibm_db_sa.base.DB2TypeCompiler.visit_SMALLINT",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_عشري": "ibm_db_sa.base.DB2TypeCompiler.visit_float",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_فارتشار": "ibm_db_sa.base.DB2TypeCompiler.visit_VARCHAR",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_فارجرافيك": "ibm_db_sa.base.DB2TypeCompiler.visit_VARGRAPHIC",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_لارج_بيناري": "ibm_db_sa.base.DB2TypeCompiler.visit_large_binary",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_لونجفارتشار": "ibm_db_sa.base.DB2TypeCompiler.visit_LONGVARCHAR",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_لونجفارجرافيك": "ibm_db_sa.base.DB2TypeCompiler.visit_LONGVARGRAPHIC",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_نص": "ibm_db_sa.base.DB2TypeCompiler.visit_string",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_نوميريك": "ibm_db_sa.base.DB2TypeCompiler.visit_numeric",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_وقت": "ibm_db_sa.base.DB2TypeCompiler.visit_time",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_ونيكود": "ibm_db_sa.base.DB2TypeCompiler.visit_unicode",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_ونيكود_نص": "ibm_db_sa.base.DB2TypeCompiler.visit_unicode_text",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_ينتيجير": "ibm_db_sa.base.DB2TypeCompiler.visit_integer",
    "يبم_دب_سا_أساس_DB_2_نوع_كومبيلير_فيسيت_ينوم": "ibm_db_sa.base.DB2TypeCompiler.visit_enum",
    "يبم_دب_سا_أساس_DB_2_يدينتيفير_بريبارير": "ibm_db_sa.base.DB2IdentifierPreparer",
    "يبم_دب_سا_أساس_DB_2_يدينتيفير_بريبارير_كوت_يدينتيفير": "ibm_db_sa.base.DB2IdentifierPreparer.quote_identifier",
    "يبم_دب_سا_أساس_DB_2_يكسيكوتيون_كونتيكست": "ibm_db_sa.base.DB2ExecutionContext",
    "يبم_دب_سا_أساس_DB_2_يكسيكوتيون_كونتيكست_فير_تسلسل": "ibm_db_sa.base.DB2ExecutionContext.fire_sequence",
    "يبم_دب_سا_أساس_XML": "ibm_db_sa.base.XML",
    "يبم_دب_سا_أساس_بولين": "ibm_db_sa.base.BOOLEAN",
    "يبم_دب_سا_أساس_جرافيك": "ibm_db_sa.base.GRAPHIC",
    "يبم_دب_سا_أساس_داوبل": "ibm_db_sa.base.DOUBLE",
    "يبم_دب_سا_أساس_دبكلوب": "ibm_db_sa.base.DBCLOB",
    "يبم_دب_سا_أساس_ديكفلوت": "ibm_db_sa.base.DECFLOAT",
    "يبم_دب_سا_أساس_ديكفلوت_بيند_بروسيسور": "ibm_db_sa.base.DECFLOAT.bind_processor",
    "يبم_دب_سا_أساس_ديكفلوت_نتيجة_بروسيسور": "ibm_db_sa.base.DECFLOAT.result_processor",
    "يبم_دب_سا_أساس_فارجرافيك": "ibm_db_sa.base.VARGRAPHIC",
    "يبم_دب_سا_أساس_لونجفارتشار": "ibm_db_sa.base.LONGVARCHAR",
    "يبم_دب_سا_أساس_لونجفارجرافيك": "ibm_db_sa.base.LONGVARGRAPHIC",
    "يبم_دب_سا_بيودبك_AS_400_دياليكت_بيودبك": "ibm_db_sa.pyodbc.AS400Dialect_pyodbc",
    "يبم_دب_سا_بيودبك_AS_400_دياليكت_بيودبك_إنشاء_كونيكت_ارجس": "ibm_db_sa.pyodbc.AS400Dialect_pyodbc.create_connect_args",
    "يبم_دب_سا_بيودبك_DB_2_دياليكت_بيودبك": "ibm_db_sa.pyodbc.DB2Dialect_pyodbc",
    "يبم_دب_سا_بيودبك_DB_2_دياليكت_بيودبك_إنشاء_كونيكت_ارجس": "ibm_db_sa.pyodbc.DB2Dialect_pyodbc.create_connect_args",
    "يبم_دب_سا_بيودبك_DB_2_يكسيكوتيون_كونتيكست_بيودبك": "ibm_db_sa.pyodbc.DB2ExecutionContext_pyodbc",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور": "ibm_db_sa.reflection.AS400Reflector",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_بريماري_مفاتيح": "ibm_db_sa.reflection.AS400Reflector.get_primary_keys",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_بك_كونسترينت": "ibm_db_sa.reflection.AS400Reflector.get_pk_constraint",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_تابل_كومينت": "ibm_db_sa.reflection.AS400Reflector.get_table_comment",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_تابل_ناميس": "ibm_db_sa.reflection.AS400Reflector.get_table_names",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_تسلسل_ناميس": "ibm_db_sa.reflection.AS400Reflector.get_sequence_names",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_ستشيما_ناميس": "ibm_db_sa.reflection.AS400Reflector.get_schema_names",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_عرض_ديفينيتيون": "ibm_db_sa.reflection.AS400Reflector.get_view_definition",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_عرض_ناميس": "ibm_db_sa.reflection.AS400Reflector.get_view_names",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_فريد_كونسترينتس": "ibm_db_sa.reflection.AS400Reflector.get_unique_constraints",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_فوريجن_مفاتيح": "ibm_db_sa.reflection.AS400Reflector.get_foreign_keys",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_كولومنس": "ibm_db_sa.reflection.AS400Reflector.get_columns",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_جلب_ينديكسيس": "ibm_db_sa.reflection.AS400Reflector.get_indexes",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_يملك_تابل": "ibm_db_sa.reflection.AS400Reflector.has_table",
    "يبم_دب_سا_ريفليكتيون_AS_400_ريفليكتور_يملك_تسلسل": "ibm_db_sa.reflection.AS400Reflector.has_sequence",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور": "ibm_db_sa.reflection.DB2Reflector",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_بريماري_مفاتيح": "ibm_db_sa.reflection.DB2Reflector.get_primary_keys",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_بك_كونسترينت": "ibm_db_sa.reflection.DB2Reflector.get_pk_constraint",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_تابل_كومينت": "ibm_db_sa.reflection.DB2Reflector.get_table_comment",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_تابل_ناميس": "ibm_db_sa.reflection.DB2Reflector.get_table_names",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_تسلسل_ناميس": "ibm_db_sa.reflection.DB2Reflector.get_sequence_names",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_تشيك_كونسترينتس": "ibm_db_sa.reflection.DB2Reflector.get_check_constraints",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_ستشيما_ناميس": "ibm_db_sa.reflection.DB2Reflector.get_schema_names",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_عرض_ديفينيتيون": "ibm_db_sa.reflection.DB2Reflector.get_view_definition",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_عرض_ناميس": "ibm_db_sa.reflection.DB2Reflector.get_view_names",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_فريد_كونسترينتس": "ibm_db_sa.reflection.DB2Reflector.get_unique_constraints",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_فوريجن_مفاتيح": "ibm_db_sa.reflection.DB2Reflector.get_foreign_keys",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_كولومنس": "ibm_db_sa.reflection.DB2Reflector.get_columns",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_ينديكسيس": "ibm_db_sa.reflection.DB2Reflector.get_indexes",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_جلب_ينكومينج_فوريجن_مفاتيح": "ibm_db_sa.reflection.DB2Reflector.get_incoming_foreign_keys",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_يملك_تابل": "ibm_db_sa.reflection.DB2Reflector.has_table",
    "يبم_دب_سا_ريفليكتيون_DB_2_ريفليكتور_يملك_تسلسل": "ibm_db_sa.reflection.DB2Reflector.has_sequence",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور": "ibm_db_sa.reflection.OS390Reflector",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_بريماري_مفاتيح": "ibm_db_sa.reflection.OS390Reflector.get_primary_keys",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_بك_كونسترينت": "ibm_db_sa.reflection.OS390Reflector.get_pk_constraint",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_تابل_كومينت": "ibm_db_sa.reflection.OS390Reflector.get_table_comment",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_تابل_ناميس": "ibm_db_sa.reflection.OS390Reflector.get_table_names",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_تسلسل_ناميس": "ibm_db_sa.reflection.OS390Reflector.get_sequence_names",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_ستشيما_ناميس": "ibm_db_sa.reflection.OS390Reflector.get_schema_names",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_عرض_ديفينيتيون": "ibm_db_sa.reflection.OS390Reflector.get_view_definition",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_عرض_ناميس": "ibm_db_sa.reflection.OS390Reflector.get_view_names",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_فريد_كونسترينتس": "ibm_db_sa.reflection.OS390Reflector.get_unique_constraints",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_فوريجن_مفاتيح": "ibm_db_sa.reflection.OS390Reflector.get_foreign_keys",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_كولومنس": "ibm_db_sa.reflection.OS390Reflector.get_columns",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_ينديكسيس": "ibm_db_sa.reflection.OS390Reflector.get_indexes",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_جلب_ينكومينج_فوريجن_مفاتيح": "ibm_db_sa.reflection.OS390Reflector.get_incoming_foreign_keys",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_يملك_تابل": "ibm_db_sa.reflection.OS390Reflector.has_table",
    "يبم_دب_سا_ريفليكتيون_OS_390_ريفليكتور_يملك_تسلسل": "ibm_db_sa.reflection.OS390Reflector.has_sequence",
    "يبم_دب_سا_ريفليكتيون_أساس_ريفليكتور": "ibm_db_sa.reflection.BaseReflector",
    "يبم_دب_سا_ريفليكتيون_أساس_ريفليكتور_دينورماليز_اسم": "ibm_db_sa.reflection.BaseReflector.denormalize_name",
    "يبم_دب_سا_ريفليكتيون_أساس_ريفليكتور_نورماليز_اسم": "ibm_db_sa.reflection.BaseReflector.normalize_name",
    "يبم_دب_سا_ريفليكتيون_كويرك_ونيكود": "ibm_db_sa.reflection.CoerceUnicode",
    "يبم_دب_سا_ريفليكتيون_كويرك_ونيكود_بروسيس_بيند_بارام": "ibm_db_sa.reflection.CoerceUnicode.process_bind_param",
    "يبم_دب_سا_ريكويريمينتس_ريكويريمينتس": "ibm_db_sa.requirements.Requirements",
    "يبم_دب_سا_لوجير_سجل_ينتري_يكسيت": "ibm_db_sa.logger.log_entry_exit",
    "يبم_دب_سا_لوجير_كونفيجور_يبمدبسا_تسجيل": "ibm_db_sa.logger.configure_ibmdbsa_logging",
    "يبم_دب_سا_لوجير_ينيت_يبمدبسا_تسجيل": "ibm_db_sa.logger.init_ibmdbsa_logging",
    "يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب": "ibm_db_sa.ibm_db.DB2Dialect_ibm_db",
    "يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_إنشاء_كونيكت_ارجس": "ibm_db_sa.ibm_db.DB2Dialect_ibm_db.create_connect_args",
    "يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_جلب_يسولاتيون_ليفيل": "ibm_db_sa.ibm_db.DB2Dialect_ibm_db.get_isolation_level",
    "يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_دو_أغلق": "ibm_db_sa.ibm_db.DB2Dialect_ibm_db.do_close",
    "يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_دو_يكسيكوت": "ibm_db_sa.ibm_db.DB2Dialect_ibm_db.do_execute",
    "يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_دو_يكسيكوتيماني": "ibm_db_sa.ibm_db.DB2Dialect_ibm_db.do_executemany",
    "يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_ريسيت_يسولاتيون_ليفيل": "ibm_db_sa.ibm_db.DB2Dialect_ibm_db.reset_isolation_level",
    "يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_ضبط_يسولاتيون_ليفيل": "ibm_db_sa.ibm_db.DB2Dialect_ibm_db.set_isolation_level",
    "يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_هل_ديسكونيكت": "ibm_db_sa.ibm_db.DB2Dialect_ibm_db.is_disconnect",
    "يبم_دب_سا_يبم_دب_DB_2_دياليكت_يبم_دب_يمبورت_دبابي": "ibm_db_sa.ibm_db.DB2Dialect_ibm_db.import_dbapi",
    "يبم_دب_سا_يبم_دب_DB_2_يكسيكوتيون_كونتيكست_يبم_دب": "ibm_db_sa.ibm_db.DB2ExecutionContext_ibm_db",
    "يبم_دب_سا_يبم_دب_DB_2_يكسيكوتيون_كونتيكست_يبم_دب_بر_يكسيك": "ibm_db_sa.ibm_db.DB2ExecutionContext_ibm_db.pre_exec",
    "يبم_دب_سا_يبم_دب_DB_2_يكسيكوتيون_كونتيكست_يبم_دب_جلب_لاسترويد": "ibm_db_sa.ibm_db.DB2ExecutionContext_ibm_db.get_lastrowid",
    "يبم_دب_سا_يبم_دب_DB_2_يكسيكوتيون_كونتيكست_يبم_دب_جلب_نتيجة_بروكسي": "ibm_db_sa.ibm_db.DB2ExecutionContext_ibm_db.get_result_proxy",
    "يبم_دب_سا_يبم_دب_اس_400_AS_400_دياليكت": "ibm_db_sa.ibm_db_as400.AS400Dialect",
}

IBM_DB_SA_CONSTS = {
    "يبم_دب_سا_أساس_SA_فيرسيون_STR": "ibm_db_sa.base.SA_VERSION_STR",
    "يبم_دب_سا_يبم_دب_SA_فيرسيون_STR": "ibm_db_sa.ibm_db.SA_VERSION_STR",
    "يبم_دب_سا_يبم_دب_SQL_ATTR_TXN_يسولاتيون": "ibm_db_sa.ibm_db.SQL_ATTR_TXN_ISOLATION",
    "يبم_دب_سا_يبم_دب_SQL_TXN_READ_كوميتيد": "ibm_db_sa.ibm_db.SQL_TXN_READ_COMMITTED",
    "يبم_دب_سا_يبم_دب_SQL_TXN_READ_ونكوميتيد": "ibm_db_sa.ibm_db.SQL_TXN_READ_UNCOMMITTED",
    "يبم_دب_سا_يبم_دب_SQL_TXN_ريبيتابل_READ": "ibm_db_sa.ibm_db.SQL_TXN_REPEATABLE_READ",
    "يبم_دب_سا_يبم_دب_SQL_TXN_سيرياليزابل": "ibm_db_sa.ibm_db.SQL_TXN_SERIALIZABLE",
    "يبم_دب_سا_يبم_دب_اس_400_SA_فيرسيون_STR": "ibm_db_sa.ibm_db_as400.SA_VERSION_STR",
}

IMPORT_MODULES = ['ibm_db_sa', 'ibm_db_sa.base', 'ibm_db_sa.ibm_db', 'ibm_db_sa.ibm_db_as400', 'ibm_db_sa.logger', 'ibm_db_sa.pyodbc', 'ibm_db_sa.reflection', 'ibm_db_sa.requirements']
IMPORT_CHECK = r"(?<![\w.])(?:ibm_db_sa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IBM_DB_SA_HELP = [
    "# ibm_db_sa - مكتبة ibm_db_sa للغة APL",
]

_IBM_DB_SA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ibm_db_sa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IBM_DB_SA_CONSTS:
        return IBM_DB_SA_CONSTS[word]
    if word in IBM_DB_SA_FUNCS:
        return IBM_DB_SA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IBM_DB_SA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IBM_DB_SA_TOKEN.sub(_ibm_db_sa_replace, text)
