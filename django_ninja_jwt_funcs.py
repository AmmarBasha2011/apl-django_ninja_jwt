"""مولّد تلقائياً — مكتبة django_ninja_jwt لـ APL.

مكتبة django_ninja_jwt — مكتبة ninja_jwt للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ninja_jwt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_NINJA_JWT_FUNCS = {
    "نينجا_اوثينتيكاتيون_JWT_أساس_اوثينتيكاتيون": "ninja_jwt.authentication.JWTBaseAuthentication",
    "نينجا_اوثينتيكاتيون_JWT_أساس_اوثينتيكاتيون_جلب_فاليداتيد_توكين": "ninja_jwt.authentication.JWTBaseAuthentication.get_validated_token",
    "نينجا_اوثينتيكاتيون_JWT_أساس_اوثينتيكاتيون_جلب_وسير": "ninja_jwt.authentication.JWTBaseAuthentication.get_user",
    "نينجا_اوثينتيكاتيون_JWT_أساس_اوثينتيكاتيون_جوت_اوثينتيكات": "ninja_jwt.authentication.JWTBaseAuthentication.jwt_authenticate",
    "نينجا_اوثينتيكاتيون_JWT_اوث": "ninja_jwt.authentication.JWTAuth",
    "نينجا_اوثينتيكاتيون_JWT_اوث_اوثينتيكات": "ninja_jwt.authentication.JWTAuth.authenticate",
    "نينجا_اوثينتيكاتيون_JWT_ستاتيليس_وسير_اوثينتيكاتيون": "ninja_jwt.authentication.JWTStatelessUserAuthentication",
    "نينجا_اوثينتيكاتيون_JWT_ستاتيليس_وسير_اوثينتيكاتيون_اوثينتيكات": "ninja_jwt.authentication.JWTStatelessUserAuthentication.authenticate",
    "نينجا_اوثينتيكاتيون_JWT_ستاتيليس_وسير_اوثينتيكاتيون_جلب_وسير": "ninja_jwt.authentication.JWTStatelessUserAuthentication.get_user",
    "نينجا_اوثينتيكاتيون_اسينك_JWT_أساس_اوثينتيكاتيون": "ninja_jwt.authentication.AsyncJWTBaseAuthentication",
    "نينجا_اوثينتيكاتيون_اسينك_JWT_أساس_اوثينتيكاتيون_اسينك_جوت_اوثينتيكات": "ninja_jwt.authentication.AsyncJWTBaseAuthentication.async_jwt_authenticate",
    "نينجا_اوثينتيكاتيون_اسينك_JWT_اوث": "ninja_jwt.authentication.AsyncJWTAuth",
    "نينجا_اوثينتيكاتيون_اسينك_JWT_اوث_اوثينتيكات": "ninja_jwt.authentication.AsyncJWTAuth.authenticate",
    "نينجا_اوثينتيكاتيون_اسينك_JWT_توكين_وسير_اوث": "ninja_jwt.authentication.AsyncJWTTokenUserAuth",
    "نينجا_اوثينتيكاتيون_اسينك_JWT_توكين_وسير_اوث_اوثينتيكات": "ninja_jwt.authentication.AsyncJWTTokenUserAuth.authenticate",
    "نينجا_اوثينتيكاتيون_افتراضي_وسير_اوثينتيكاتيون_رول": "ninja_jwt.authentication.default_user_authentication_rule",
    "نينجا_باكيندس_توكين_باكيند": "ninja_jwt.backends.TokenBackend",
    "نينجا_باكيندس_توكين_باكيند_جلب_فيريفينج_مفتاح": "ninja_jwt.backends.TokenBackend.get_verifying_key",
    "نينجا_باكيندس_توكين_باكيند_جلب_ليوي": "ninja_jwt.backends.TokenBackend.get_leeway",
    "نينجا_باكيندس_توكين_باكيند_ديكود": "ninja_jwt.backends.TokenBackend.decode",
    "نينجا_باكيندس_توكين_باكيند_ينكود": "ninja_jwt.backends.TokenBackend.encode",
    "نينجا_توكين_بلاكليست_ابس_توكين_بلاكليست_إعداد": "ninja_jwt.token_blacklist.apps.TokenBlacklistConfig",
    "نينجا_توكين_بلاكليست_ادمين_اوتستاندينج_توكين_ادمين": "ninja_jwt.token_blacklist.admin.OutstandingTokenAdmin",
    "نينجا_توكين_بلاكليست_ادمين_اوتستاندينج_توكين_ادمين_جلب_ريدونلي_فيلدس": "ninja_jwt.token_blacklist.admin.OutstandingTokenAdmin.get_readonly_fields",
    "نينجا_توكين_بلاكليست_ادمين_اوتستاندينج_توكين_ادمين_جلب_كويريسيت": "ninja_jwt.token_blacklist.admin.OutstandingTokenAdmin.get_queryset",
    "نينجا_توكين_بلاكليست_ادمين_اوتستاندينج_توكين_ادمين_يملك_أضف_بيرميسيون": "ninja_jwt.token_blacklist.admin.OutstandingTokenAdmin.has_add_permission",
    "نينجا_توكين_بلاكليست_ادمين_اوتستاندينج_توكين_ادمين_يملك_احذف_بيرميسيون": "ninja_jwt.token_blacklist.admin.OutstandingTokenAdmin.has_delete_permission",
    "نينجا_توكين_بلاكليست_ادمين_اوتستاندينج_توكين_ادمين_يملك_تشانج_بيرميسيون": "ninja_jwt.token_blacklist.admin.OutstandingTokenAdmin.has_change_permission",
    "نينجا_توكين_بلاكليست_ادمين_بلاكليستيد_توكين_ادمين": "ninja_jwt.token_blacklist.admin.BlacklistedTokenAdmin",
    "نينجا_توكين_بلاكليست_ادمين_بلاكليستيد_توكين_ادمين_توكين_جتي": "ninja_jwt.token_blacklist.admin.BlacklistedTokenAdmin.token_jti",
    "نينجا_توكين_بلاكليست_ادمين_بلاكليستيد_توكين_ادمين_توكين_كريتيد_عند": "ninja_jwt.token_blacklist.admin.BlacklistedTokenAdmin.token_created_at",
    "نينجا_توكين_بلاكليست_ادمين_بلاكليستيد_توكين_ادمين_توكين_وسير": "ninja_jwt.token_blacklist.admin.BlacklistedTokenAdmin.token_user",
    "نينجا_توكين_بلاكليست_ادمين_بلاكليستيد_توكين_ادمين_توكين_ينتهي_عند": "ninja_jwt.token_blacklist.admin.BlacklistedTokenAdmin.token_expires_at",
    "نينجا_توكين_بلاكليست_ادمين_بلاكليستيد_توكين_ادمين_جلب_كويريسيت": "ninja_jwt.token_blacklist.admin.BlacklistedTokenAdmin.get_queryset",
    "نينجا_توكين_بلاكليست_ماناجيمينت_كوماندس_فلوشيكسبيريدتوكينس_كوماند": "ninja_jwt.token_blacklist.management.commands.flushexpiredtokens.Command",
    "نينجا_توكين_بلاكليست_ماناجيمينت_كوماندس_فلوشيكسبيريدتوكينس_كوماند_هاندل": "ninja_jwt.token_blacklist.management.commands.flushexpiredtokens.Command.handle",
    "نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين": "ninja_jwt.token_blacklist.models.OutstandingToken",
    "نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_توكين": "ninja_jwt.token_blacklist.models.OutstandingToken.token",
    "نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_جتي": "ninja_jwt.token_blacklist.models.OutstandingToken.jti",
    "نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_جلب_التالي_حسب_ينتهي_عند": "ninja_jwt.token_blacklist.models.OutstandingToken.get_next_by_expires_at",
    "نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_جلب_بريفياوس_حسب_ينتهي_عند": "ninja_jwt.token_blacklist.models.OutstandingToken.get_previous_by_expires_at",
    "نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_كريتيد_عند": "ninja_jwt.token_blacklist.models.OutstandingToken.created_at",
    "نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_وبجيكتس": "ninja_jwt.token_blacklist.models.OutstandingToken.objects",
    "نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_يد": "ninja_jwt.token_blacklist.models.OutstandingToken.id",
    "نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_ينتهي_عند": "ninja_jwt.token_blacklist.models.OutstandingToken.expires_at",
    "نينجا_توكين_بلاكليست_موديلس_بلاكليستيد_توكين": "ninja_jwt.token_blacklist.models.BlacklistedToken",
    "نينجا_توكين_بلاكليست_موديلس_بلاكليستيد_توكين_بلاكليستيد_عند": "ninja_jwt.token_blacklist.models.BlacklistedToken.blacklisted_at",
    "نينجا_توكين_بلاكليست_موديلس_بلاكليستيد_توكين_جلب_التالي_حسب_بلاكليستيد_عند": "ninja_jwt.token_blacklist.models.BlacklistedToken.get_next_by_blacklisted_at",
    "نينجا_توكين_بلاكليست_موديلس_بلاكليستيد_توكين_جلب_بريفياوس_حسب_بلاكليستيد_عند": "ninja_jwt.token_blacklist.models.BlacklistedToken.get_previous_by_blacklisted_at",
    "نينجا_توكين_بلاكليست_موديلس_بلاكليستيد_توكين_وبجيكتس": "ninja_jwt.token_blacklist.models.BlacklistedToken.objects",
    "نينجا_توكين_بلاكليست_موديلس_بلاكليستيد_توكين_يد": "ninja_jwt.token_blacklist.models.BlacklistedToken.id",
    "نينجا_توكينس_اكسيس_توكين": "ninja_jwt.tokens.AccessToken",
    "نينجا_توكينس_بلاكليست_ميكسين": "ninja_jwt.tokens.BlacklistMixin",
    "نينجا_توكينس_بلاكليست_ميكسين_بلاكليست": "ninja_jwt.tokens.BlacklistMixin.blacklist",
    "نينجا_توكينس_بلاكليست_ميكسين_تشيك_بلاكليست": "ninja_jwt.tokens.BlacklistMixin.check_blacklist",
    "نينجا_توكينس_بلاكليست_ميكسين_فور_وسير": "ninja_jwt.tokens.BlacklistMixin.for_user",
    "نينجا_توكينس_بلاكليست_ميكسين_فيريفي": "ninja_jwt.tokens.BlacklistMixin.verify",
    "نينجا_توكينس_توكين": "ninja_jwt.tokens.Token",
    "نينجا_توكينس_توكين_تشيك_يكسب": "ninja_jwt.tokens.Token.check_exp",
    "نينجا_توكينس_توكين_جلب": "ninja_jwt.tokens.Token.get",
    "نينجا_توكينس_توكين_جلب_توكين_باكيند": "ninja_jwt.tokens.Token.get_token_backend",
    "نينجا_توكينس_توكين_ضبط_جتي": "ninja_jwt.tokens.Token.set_jti",
    "نينجا_توكينس_توكين_ضبط_يات": "ninja_jwt.tokens.Token.set_iat",
    "نينجا_توكينس_توكين_ضبط_يكسب": "ninja_jwt.tokens.Token.set_exp",
    "نينجا_توكينس_توكين_فور_وسير": "ninja_jwt.tokens.Token.for_user",
    "نينجا_توكينس_توكين_فيريفي": "ninja_jwt.tokens.Token.verify",
    "نينجا_توكينس_توكين_فيريفي_توكين_نوع": "ninja_jwt.tokens.Token.verify_token_type",
    "نينجا_توكينس_ريفريش_توكين": "ninja_jwt.tokens.RefreshToken",
    "نينجا_توكينس_منزلق_توكين": "ninja_jwt.tokens.SlidingToken",
    "نينجا_توكينس_ونتيبيد_توكين": "ninja_jwt.tokens.UntypedToken",
    "نينجا_توكينس_ونتيبيد_توكين_فيريفي_توكين_نوع": "ninja_jwt.tokens.UntypedToken.verify_token_type",
    "نينجا_راوتيرس_بلاكليست_بلاكليست_توكين": "ninja_jwt.routers.blacklist.blacklist_token",
    "نينجا_راوتيرس_فيريفي_فيريفي_توكين": "ninja_jwt.routers.verify.verify_token",
    "نينجا_راوتيرس_وبتين_ريفريش_توكين": "ninja_jwt.routers.obtain.refresh_token",
    "نينجا_راوتيرس_وبتين_ريفريش_توكين_منزلق": "ninja_jwt.routers.obtain.refresh_token_sliding",
    "نينجا_راوتيرس_وبتين_وبتين_توكين": "ninja_jwt.routers.obtain.obtain_token",
    "نينجا_راوتيرس_وبتين_وبتين_توكين_منزلق_توكين": "ninja_jwt.routers.obtain.obtain_token_sliding_token",
    "نينجا_ستشيما_اوث_وسير_ستشيما": "ninja_jwt.schema.AuthUserSchema",
    "نينجا_ستشيما_توكين_بلاكليست_ينبوت_ستشيما": "ninja_jwt.schema.TokenBlacklistInputSchema",
    "نينجا_ستشيما_توكين_بلاكليست_ينبوت_ستشيما_إلى_ريسبونس_ستشيما": "ninja_jwt.schema.TokenBlacklistInputSchema.to_response_schema",
    "نينجا_ستشيما_توكين_بلاكليست_ينبوت_ستشيما_جلب_ريسبونس_ستشيما": "ninja_jwt.schema.TokenBlacklistInputSchema.get_response_schema",
    "نينجا_ستشيما_توكين_بلاكليست_ينبوت_ستشيما_فاليدات_ستشيما": "ninja_jwt.schema.TokenBlacklistInputSchema.validate_schema",
    "نينجا_ستشيما_توكين_ريفريش_اوتبوت_ستشيما": "ninja_jwt.schema.TokenRefreshOutputSchema",
    "نينجا_ستشيما_توكين_ريفريش_اوتبوت_ستشيما_فاليدات_ستشيما": "ninja_jwt.schema.TokenRefreshOutputSchema.validate_schema",
    "نينجا_ستشيما_توكين_ريفريش_منزلق_اوتبوت_ستشيما": "ninja_jwt.schema.TokenRefreshSlidingOutputSchema",
    "نينجا_ستشيما_توكين_ريفريش_منزلق_اوتبوت_ستشيما_فاليدات_ستشيما": "ninja_jwt.schema.TokenRefreshSlidingOutputSchema.validate_schema",
    "نينجا_ستشيما_توكين_ريفريش_منزلق_ينبوت_ستشيما": "ninja_jwt.schema.TokenRefreshSlidingInputSchema",
    "نينجا_ستشيما_توكين_ريفريش_منزلق_ينبوت_ستشيما_جلب_ريسبونس_ستشيما": "ninja_jwt.schema.TokenRefreshSlidingInputSchema.get_response_schema",
    "نينجا_ستشيما_توكين_ريفريش_منزلق_ينبوت_ستشيما_فاليدات_ستشيما": "ninja_jwt.schema.TokenRefreshSlidingInputSchema.validate_schema",
    "نينجا_ستشيما_توكين_ريفريش_ينبوت_ستشيما": "ninja_jwt.schema.TokenRefreshInputSchema",
    "نينجا_ستشيما_توكين_ريفريش_ينبوت_ستشيما_جلب_ريسبونس_ستشيما": "ninja_jwt.schema.TokenRefreshInputSchema.get_response_schema",
    "نينجا_ستشيما_توكين_ريفريش_ينبوت_ستشيما_فاليدات_ستشيما": "ninja_jwt.schema.TokenRefreshInputSchema.validate_schema",
    "نينجا_ستشيما_توكين_فيريفي_ينبوت_ستشيما": "ninja_jwt.schema.TokenVerifyInputSchema",
    "نينجا_ستشيما_توكين_فيريفي_ينبوت_ستشيما_إلى_ريسبونس_ستشيما": "ninja_jwt.schema.TokenVerifyInputSchema.to_response_schema",
    "نينجا_ستشيما_توكين_فيريفي_ينبوت_ستشيما_جلب_ريسبونس_ستشيما": "ninja_jwt.schema.TokenVerifyInputSchema.get_response_schema",
    "نينجا_ستشيما_توكين_فيريفي_ينبوت_ستشيما_فاليدات_ستشيما": "ninja_jwt.schema.TokenVerifyInputSchema.validate_schema",
    "نينجا_ستشيما_توكين_وبتين_زوج_اوتبوت_ستشيما": "ninja_jwt.schema.TokenObtainPairOutputSchema",
    "نينجا_ستشيما_توكين_وبتين_زوج_ينبوت_ستشيما": "ninja_jwt.schema.TokenObtainPairInputSchema",
    "نينجا_ستشيما_توكين_وبتين_زوج_ينبوت_ستشيما_جلب_توكين": "ninja_jwt.schema.TokenObtainPairInputSchema.get_token",
    "نينجا_ستشيما_توكين_وبتين_زوج_ينبوت_ستشيما_جلب_ريسبونس_ستشيما": "ninja_jwt.schema.TokenObtainPairInputSchema.get_response_schema",
    "نينجا_ستشيما_توكين_وبتين_منزلق_اوتبوت_ستشيما": "ninja_jwt.schema.TokenObtainSlidingOutputSchema",
    "نينجا_ستشيما_توكين_وبتين_منزلق_ينبوت_ستشيما": "ninja_jwt.schema.TokenObtainSlidingInputSchema",
    "نينجا_ستشيما_توكين_وبتين_منزلق_ينبوت_ستشيما_جلب_توكين": "ninja_jwt.schema.TokenObtainSlidingInputSchema.get_token",
    "نينجا_ستشيما_توكين_وبتين_منزلق_ينبوت_ستشيما_جلب_ريسبونس_ستشيما": "ninja_jwt.schema.TokenObtainSlidingInputSchema.get_response_schema",
    "نينجا_ستشيما_توكين_وبتين_ينبوت_ستشيما_أساس": "ninja_jwt.schema.TokenObtainInputSchemaBase",
    "نينجا_ستشيما_توكين_ينبوت_ستشيما_ميكسين": "ninja_jwt.schema.TokenInputSchemaMixin",
    "نينجا_ستشيما_توكين_ينبوت_ستشيما_ميكسين_اوتبوت_ستشيما": "ninja_jwt.schema.TokenInputSchemaMixin.output_schema",
    "نينجا_ستشيما_توكين_ينبوت_ستشيما_ميكسين_اوثينتيكات": "ninja_jwt.schema.TokenInputSchemaMixin.authenticate",
    "نينجا_ستشيما_توكين_ينبوت_ستشيما_ميكسين_تشيك_وسير_اوثينتيكاتيون_رول": "ninja_jwt.schema.TokenInputSchemaMixin.check_user_authentication_rule",
    "نينجا_ستشيما_توكين_ينبوت_ستشيما_ميكسين_جلب_توكين": "ninja_jwt.schema.TokenInputSchemaMixin.get_token",
    "نينجا_ستشيما_توكين_ينبوت_ستشيما_ميكسين_فاليدات_قيم": "ninja_jwt.schema.TokenInputSchemaMixin.validate_values",
    "نينجا_ستشيما_ستشيما_ينبوت_سيرفيك": "ninja_jwt.schema.SchemaInputService",
    "نينجا_ستشيما_ستشيما_ينبوت_سيرفيك_جلب_ريكويست": "ninja_jwt.schema.SchemaInputService.get_request",
    "نينجا_ستشيما_ستشيما_ينبوت_سيرفيك_جلب_قيم": "ninja_jwt.schema.SchemaInputService.get_values",
    "نينجا_ستشيما_كونترول_ستشيما_كونترول": "ninja_jwt.schema_control.SchemaControl",
    "نينجا_ستشيما_كونترول_ستشيما_كونترول_فاليدات_نوع": "ninja_jwt.schema_control.SchemaControl.validate_type",
    "نينجا_ستشيما_ينبوت_ستشيما_ميكسين": "ninja_jwt.schema.InputSchemaMixin",
    "نينجا_ستشيما_ينبوت_ستشيما_ميكسين_إلى_ريسبونس_ستشيما": "ninja_jwt.schema.InputSchemaMixin.to_response_schema",
    "نينجا_ستشيما_ينبوت_ستشيما_ميكسين_جلب_ريسبونس_ستشيما": "ninja_jwt.schema.InputSchemaMixin.get_response_schema",
    "نينجا_سيتينجس_ريلود_ابي_سيتينجس": "ninja_jwt.settings.reload_api_settings",
    "نينجا_سيتينجس_نينجا_JWT_سيتينجس": "ninja_jwt.settings.NinjaJWTSettings",
    "نينجا_سيتينجس_نينجا_JWT_وسير_ديفينيد_سيتينجس_مابير": "ninja_jwt.settings.NinjaJWTUserDefinedSettingsMapper",
    "نينجا_كومبات_ريموفيد_ين_دجانجو_20_وارنينج": "ninja_jwt.compat.RemovedInDjango20Warning",
    "نينجا_كومبات_كالابل_منطقي": "ninja_jwt.compat.CallableBool",
    "نينجا_كونترولير_اسينك_توكين_بلاك_قائمة_كونترولير": "ninja_jwt.controller.AsyncTokenBlackListController",
    "نينجا_كونترولير_اسينك_توكين_بلاك_قائمة_كونترولير_بلاكليست_توكين": "ninja_jwt.controller.AsyncTokenBlackListController.blacklist_token",
    "نينجا_كونترولير_اسينك_توكين_فيريفيكاتيون_كونترولير": "ninja_jwt.controller.AsyncTokenVerificationController",
    "نينجا_كونترولير_اسينك_توكين_فيريفيكاتيون_كونترولير_فيريفي_توكين": "ninja_jwt.controller.AsyncTokenVerificationController.verify_token",
    "نينجا_كونترولير_اسينك_توكين_وبتين_زوج_كونترولير": "ninja_jwt.controller.AsyncTokenObtainPairController",
    "نينجا_كونترولير_اسينك_توكين_وبتين_زوج_كونترولير_ريفريش_توكين": "ninja_jwt.controller.AsyncTokenObtainPairController.refresh_token",
    "نينجا_كونترولير_اسينك_توكين_وبتين_زوج_كونترولير_وبتين_توكين": "ninja_jwt.controller.AsyncTokenObtainPairController.obtain_token",
    "نينجا_كونترولير_اسينك_توكين_وبتين_منزلق_كونترولير": "ninja_jwt.controller.AsyncTokenObtainSlidingController",
    "نينجا_كونترولير_اسينك_توكين_وبتين_منزلق_كونترولير_ريفريش_توكين": "ninja_jwt.controller.AsyncTokenObtainSlidingController.refresh_token",
    "نينجا_كونترولير_اسينك_توكين_وبتين_منزلق_كونترولير_وبتين_توكين": "ninja_jwt.controller.AsyncTokenObtainSlidingController.obtain_token",
    "نينجا_كونترولير_اسينك_نينجا_JWT_افتراضي_كونترولير": "ninja_jwt.controller.AsyncNinjaJWTDefaultController",
    "نينجا_كونترولير_اسينك_نينجا_JWT_منزلق_كونترولير": "ninja_jwt.controller.AsyncNinjaJWTSlidingController",
    "نينجا_كونترولير_توكين_بلاك_قائمة_كونترولير": "ninja_jwt.controller.TokenBlackListController",
    "نينجا_كونترولير_توكين_بلاك_قائمة_كونترولير_بلاكليست_توكين": "ninja_jwt.controller.TokenBlackListController.blacklist_token",
    "نينجا_كونترولير_توكين_فيريفيكاتيون_كونترولير": "ninja_jwt.controller.TokenVerificationController",
    "نينجا_كونترولير_توكين_فيريفيكاتيون_كونترولير_فيريفي_توكين": "ninja_jwt.controller.TokenVerificationController.verify_token",
    "نينجا_كونترولير_توكين_وبتين_زوج_كونترولير": "ninja_jwt.controller.TokenObtainPairController",
    "نينجا_كونترولير_توكين_وبتين_زوج_كونترولير_ريفريش_توكين": "ninja_jwt.controller.TokenObtainPairController.refresh_token",
    "نينجا_كونترولير_توكين_وبتين_زوج_كونترولير_وبتين_توكين": "ninja_jwt.controller.TokenObtainPairController.obtain_token",
    "نينجا_كونترولير_توكين_وبتين_منزلق_كونترولير": "ninja_jwt.controller.TokenObtainSlidingController",
    "نينجا_كونترولير_توكين_وبتين_منزلق_كونترولير_ريفريش_توكين": "ninja_jwt.controller.TokenObtainSlidingController.refresh_token",
    "نينجا_كونترولير_توكين_وبتين_منزلق_كونترولير_وبتين_توكين": "ninja_jwt.controller.TokenObtainSlidingController.obtain_token",
    "نينجا_كونترولير_نينجا_JWT_افتراضي_كونترولير": "ninja_jwt.controller.NinjaJWTDefaultController",
    "نينجا_كونترولير_نينجا_JWT_منزلق_كونترولير": "ninja_jwt.controller.NinjaJWTSlidingController",
    "نينجا_موديلس_توكين_وسير": "ninja_jwt.models.TokenUser",
    "نينجا_موديلس_توكين_وسير_احذف": "ninja_jwt.models.TokenUser.delete",
    "نينجا_موديلس_توكين_وسير_بك": "ninja_jwt.models.TokenUser.pk",
    "نينجا_موديلس_توكين_وسير_تشيك_باسورد": "ninja_jwt.models.TokenUser.check_password",
    "نينجا_موديلس_توكين_وسير_جلب_جمّع_بيرميسيونس": "ninja_jwt.models.TokenUser.get_group_permissions",
    "نينجا_موديلس_توكين_وسير_جلب_كل_بيرميسيونس": "ninja_jwt.models.TokenUser.get_all_permissions",
    "نينجا_موديلس_توكين_وسير_جلب_وسيرنام": "ninja_jwt.models.TokenUser.get_username",
    "نينجا_موديلس_توكين_وسير_ساف": "ninja_jwt.models.TokenUser.save",
    "نينجا_موديلس_توكين_وسير_ضبط_باسورد": "ninja_jwt.models.TokenUser.set_password",
    "نينجا_موديلس_توكين_وسير_هل_ستاف": "ninja_jwt.models.TokenUser.is_staff",
    "نينجا_موديلس_توكين_وسير_هل_سوبيروسير": "ninja_jwt.models.TokenUser.is_superuser",
    "نينجا_موديلس_توكين_وسير_وسيرنام": "ninja_jwt.models.TokenUser.username",
    "نينجا_موديلس_توكين_وسير_يد": "ninja_jwt.models.TokenUser.id",
    "نينجا_موديلس_توكين_وسير_يملك_بيرم": "ninja_jwt.models.TokenUser.has_perm",
    "نينجا_موديلس_توكين_وسير_يملك_بيرمس": "ninja_jwt.models.TokenUser.has_perms",
    "نينجا_موديلس_توكين_وسير_يملك_مودول_بيرمس": "ninja_jwt.models.TokenUser.has_module_perms",
    "نينجا_وتيلس_اوار_وتكنو": "ninja_jwt.utils.aware_utcnow",
    "نينجا_وتيلس_تاريخ_ووقت_إلى_يبوتش": "ninja_jwt.utils.datetime_to_epoch",
    "نينجا_وتيلس_تاريخ_ووقت_فروم_يبوتش": "ninja_jwt.utils.datetime_from_epoch",
    "نينجا_وتيلس_توكين_خطأ": "ninja_jwt.utils.token_error",
    "نينجا_وتيلس_فورمات_كسول": "ninja_jwt.utils.format_lazy",
    "نينجا_وتيلس_ماك_وتك": "ninja_jwt.utils.make_utc",
    "نينجا_وتيلس_يمبورت_كالابل": "ninja_jwt.utils.import_callable",
    "نينجا_يكسيبتيونس_اوثينتيكاتيون_فيليد": "ninja_jwt.exceptions.AuthenticationFailed",
    "نينجا_يكسيبتيونس_توكين_باكيند_خطأ": "ninja_jwt.exceptions.TokenBackendError",
    "نينجا_يكسيبتيونس_توكين_خطأ": "ninja_jwt.exceptions.TokenError",
    "نينجا_يكسيبتيونس_ديتيل_قاموس_ميكسين": "ninja_jwt.exceptions.DetailDictMixin",
    "نينجا_يكسيبتيونس_فاليداتيون_خطأ": "ninja_jwt.exceptions.ValidationError",
    "نينجا_يكسيبتيونس_ينفاليد_توكين": "ninja_jwt.exceptions.InvalidToken",
}

DJANGO_NINJA_JWT_CONSTS = {
    "نينجا_باكيندس_JWK_كلينت_افيلابل": "ninja_jwt.backends.JWK_CLIENT_AVAILABLE",
    "نينجا_ستشيما_كونترول_TYPE_تشيكينج": "ninja_jwt.schema_control.TYPE_CHECKING",
}

IMPORT_MODULES = ['ninja_jwt', 'ninja_jwt.authentication', 'ninja_jwt.backends', 'ninja_jwt.compat', 'ninja_jwt.controller', 'ninja_jwt.exceptions', 'ninja_jwt.models', 'ninja_jwt.routers.blacklist', 'ninja_jwt.routers.obtain', 'ninja_jwt.routers.verify', 'ninja_jwt.schema', 'ninja_jwt.schema_control', 'ninja_jwt.settings', 'ninja_jwt.token_blacklist.admin', 'ninja_jwt.token_blacklist.apps', 'ninja_jwt.token_blacklist.management.commands.flushexpiredtokens', 'ninja_jwt.token_blacklist.migrations.0001_initial', 'ninja_jwt.token_blacklist.migrations.0002_outstandingtoken_jti_hex', 'ninja_jwt.token_blacklist.migrations.0003_auto_20171017_2007', 'ninja_jwt.token_blacklist.migrations.0004_auto_20171017_2013', 'ninja_jwt.token_blacklist.migrations.0005_remove_outstandingtoken_jti', 'ninja_jwt.token_blacklist.migrations.0006_auto_20171017_2113', 'ninja_jwt.token_blacklist.migrations.0007_auto_20171017_2214', 'ninja_jwt.token_blacklist.migrations.0008_migrate_to_bigautofield', 'ninja_jwt.token_blacklist.migrations.0010_fix_migrate_to_bigautofield', 'ninja_jwt.token_blacklist.migrations.0011_linearizes_history', 'ninja_jwt.token_blacklist.migrations.0012_alter_outstandingtoken_user', 'ninja_jwt.token_blacklist.models', 'ninja_jwt.tokens', 'ninja_jwt.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ninja_jwt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_NINJA_JWT_HELP = [
    "# django_ninja_jwt - مكتبة django_ninja_jwt — مكتبة ninja_jwt للغة APL للغة APL",
]

_DJANGO_NINJA_JWT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_ninja_jwt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_NINJA_JWT_CONSTS:
        return DJANGO_NINJA_JWT_CONSTS[word]
    if word in DJANGO_NINJA_JWT_FUNCS:
        return DJANGO_NINJA_JWT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_NINJA_JWT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_NINJA_JWT_TOKEN.sub(_django_ninja_jwt_replace, text)
