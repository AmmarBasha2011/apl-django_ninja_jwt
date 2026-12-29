Last updated: 2026-12-07

# مكتبة django_ninja_jwt للغة APL

مكتبة ninja_jwt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ninja_jwt`.

## التثبيت

```
عمار مكتبة تحميل django_ninja_jwt
```

أو من داخل مشروعك:

```apl
استورد ninja_jwt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ninja_jwt`، فلازم تكون متسطبة:

```
pip install django-ninja-jwt
```

## الكلمات اللي بتضيفها

**179 عنصراً عربياً** (الدوال: 177، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نينجا_اوثينتيكاتيون_JWT_أساس_اوثينتيكاتيون` | `ninja_jwt.authentication.JWTBaseAuthentication` | دالة |
| `نينجا_اوثينتيكاتيون_JWT_أساس_اوثينتيكاتيون_جلب_فاليداتيد_توكين` | `ninja_jwt.authentication.JWTBaseAuthentication.get_validated_token` | دالة |
| `نينجا_اوثينتيكاتيون_JWT_أساس_اوثينتيكاتيون_جلب_وسير` | `ninja_jwt.authentication.JWTBaseAuthentication.get_user` | دالة |
| `نينجا_اوثينتيكاتيون_JWT_أساس_اوثينتيكاتيون_جوت_اوثينتيكات` | `ninja_jwt.authentication.JWTBaseAuthentication.jwt_authenticate` | دالة |
| `نينجا_اوثينتيكاتيون_JWT_اوث` | `ninja_jwt.authentication.JWTAuth` | دالة |
| `نينجا_اوثينتيكاتيون_JWT_اوث_اوثينتيكات` | `ninja_jwt.authentication.JWTAuth.authenticate` | دالة |
| `نينجا_اوثينتيكاتيون_JWT_ستاتيليس_وسير_اوثينتيكاتيون` | `ninja_jwt.authentication.JWTStatelessUserAuthentication` | دالة |
| `نينجا_اوثينتيكاتيون_JWT_ستاتيليس_وسير_اوثينتيكاتيون_اوثينتيكات` | `ninja_jwt.authentication.JWTStatelessUserAuthentication.authenticate` | دالة |
| `نينجا_اوثينتيكاتيون_JWT_ستاتيليس_وسير_اوثينتيكاتيون_جلب_وسير` | `ninja_jwt.authentication.JWTStatelessUserAuthentication.get_user` | دالة |
| `نينجا_اوثينتيكاتيون_اسينك_JWT_أساس_اوثينتيكاتيون` | `ninja_jwt.authentication.AsyncJWTBaseAuthentication` | دالة |
| `نينجا_اوثينتيكاتيون_اسينك_JWT_أساس_اوثينتيكاتيون_اسينك_جوت_اوثينتيكات` | `ninja_jwt.authentication.AsyncJWTBaseAuthentication.async_jwt_authenticate` | دالة |
| `نينجا_اوثينتيكاتيون_اسينك_JWT_اوث` | `ninja_jwt.authentication.AsyncJWTAuth` | دالة |
| `نينجا_اوثينتيكاتيون_اسينك_JWT_اوث_اوثينتيكات` | `ninja_jwt.authentication.AsyncJWTAuth.authenticate` | دالة |
| `نينجا_اوثينتيكاتيون_اسينك_JWT_توكين_وسير_اوث` | `ninja_jwt.authentication.AsyncJWTTokenUserAuth` | دالة |
| `نينجا_اوثينتيكاتيون_اسينك_JWT_توكين_وسير_اوث_اوثينتيكات` | `ninja_jwt.authentication.AsyncJWTTokenUserAuth.authenticate` | دالة |
| `نينجا_اوثينتيكاتيون_افتراضي_وسير_اوثينتيكاتيون_رول` | `ninja_jwt.authentication.default_user_authentication_rule` | دالة |
| `نينجا_باكيندس_توكين_باكيند` | `ninja_jwt.backends.TokenBackend` | دالة |
| `نينجا_باكيندس_توكين_باكيند_جلب_فيريفينج_مفتاح` | `ninja_jwt.backends.TokenBackend.get_verifying_key` | دالة |
| `نينجا_باكيندس_توكين_باكيند_جلب_ليوي` | `ninja_jwt.backends.TokenBackend.get_leeway` | دالة |
| `نينجا_باكيندس_توكين_باكيند_ديكود` | `ninja_jwt.backends.TokenBackend.decode` | دالة |
| `نينجا_باكيندس_توكين_باكيند_ينكود` | `ninja_jwt.backends.TokenBackend.encode` | دالة |
| `نينجا_توكين_بلاكليست_ابس_توكين_بلاكليست_إعداد` | `ninja_jwt.token_blacklist.apps.TokenBlacklistConfig` | دالة |
| `نينجا_توكين_بلاكليست_ادمين_اوتستاندينج_توكين_ادمين` | `ninja_jwt.token_blacklist.admin.OutstandingTokenAdmin` | دالة |
| `نينجا_توكين_بلاكليست_ادمين_اوتستاندينج_توكين_ادمين_جلب_ريدونلي_فيلدس` | `ninja_jwt.token_blacklist.admin.OutstandingTokenAdmin.get_readonly_fields` | دالة |
| `نينجا_توكين_بلاكليست_ادمين_اوتستاندينج_توكين_ادمين_جلب_كويريسيت` | `ninja_jwt.token_blacklist.admin.OutstandingTokenAdmin.get_queryset` | دالة |
| `نينجا_توكين_بلاكليست_ادمين_اوتستاندينج_توكين_ادمين_يملك_أضف_بيرميسيون` | `ninja_jwt.token_blacklist.admin.OutstandingTokenAdmin.has_add_permission` | دالة |
| `نينجا_توكين_بلاكليست_ادمين_اوتستاندينج_توكين_ادمين_يملك_احذف_بيرميسيون` | `ninja_jwt.token_blacklist.admin.OutstandingTokenAdmin.has_delete_permission` | دالة |
| `نينجا_توكين_بلاكليست_ادمين_اوتستاندينج_توكين_ادمين_يملك_تشانج_بيرميسيون` | `ninja_jwt.token_blacklist.admin.OutstandingTokenAdmin.has_change_permission` | دالة |
| `نينجا_توكين_بلاكليست_ادمين_بلاكليستيد_توكين_ادمين` | `ninja_jwt.token_blacklist.admin.BlacklistedTokenAdmin` | دالة |
| `نينجا_توكين_بلاكليست_ادمين_بلاكليستيد_توكين_ادمين_توكين_جتي` | `ninja_jwt.token_blacklist.admin.BlacklistedTokenAdmin.token_jti` | دالة |
| `نينجا_توكين_بلاكليست_ادمين_بلاكليستيد_توكين_ادمين_توكين_كريتيد_عند` | `ninja_jwt.token_blacklist.admin.BlacklistedTokenAdmin.token_created_at` | دالة |
| `نينجا_توكين_بلاكليست_ادمين_بلاكليستيد_توكين_ادمين_توكين_وسير` | `ninja_jwt.token_blacklist.admin.BlacklistedTokenAdmin.token_user` | دالة |
| `نينجا_توكين_بلاكليست_ادمين_بلاكليستيد_توكين_ادمين_توكين_ينتهي_عند` | `ninja_jwt.token_blacklist.admin.BlacklistedTokenAdmin.token_expires_at` | دالة |
| `نينجا_توكين_بلاكليست_ادمين_بلاكليستيد_توكين_ادمين_جلب_كويريسيت` | `ninja_jwt.token_blacklist.admin.BlacklistedTokenAdmin.get_queryset` | دالة |
| `نينجا_توكين_بلاكليست_ماناجيمينت_كوماندس_فلوشيكسبيريدتوكينس_كوماند` | `ninja_jwt.token_blacklist.management.commands.flushexpiredtokens.Command` | دالة |
| `نينجا_توكين_بلاكليست_ماناجيمينت_كوماندس_فلوشيكسبيريدتوكينس_كوماند_هاندل` | `ninja_jwt.token_blacklist.management.commands.flushexpiredtokens.Command.handle` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين` | `ninja_jwt.token_blacklist.models.OutstandingToken` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_توكين` | `ninja_jwt.token_blacklist.models.OutstandingToken.token` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_جتي` | `ninja_jwt.token_blacklist.models.OutstandingToken.jti` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_جلب_التالي_حسب_ينتهي_عند` | `ninja_jwt.token_blacklist.models.OutstandingToken.get_next_by_expires_at` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_جلب_بريفياوس_حسب_ينتهي_عند` | `ninja_jwt.token_blacklist.models.OutstandingToken.get_previous_by_expires_at` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_كريتيد_عند` | `ninja_jwt.token_blacklist.models.OutstandingToken.created_at` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_وبجيكتس` | `ninja_jwt.token_blacklist.models.OutstandingToken.objects` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_يد` | `ninja_jwt.token_blacklist.models.OutstandingToken.id` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_اوتستاندينج_توكين_ينتهي_عند` | `ninja_jwt.token_blacklist.models.OutstandingToken.expires_at` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_بلاكليستيد_توكين` | `ninja_jwt.token_blacklist.models.BlacklistedToken` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_بلاكليستيد_توكين_بلاكليستيد_عند` | `ninja_jwt.token_blacklist.models.BlacklistedToken.blacklisted_at` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_بلاكليستيد_توكين_جلب_التالي_حسب_بلاكليستيد_عند` | `ninja_jwt.token_blacklist.models.BlacklistedToken.get_next_by_blacklisted_at` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_بلاكليستيد_توكين_جلب_بريفياوس_حسب_بلاكليستيد_عند` | `ninja_jwt.token_blacklist.models.BlacklistedToken.get_previous_by_blacklisted_at` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_بلاكليستيد_توكين_وبجيكتس` | `ninja_jwt.token_blacklist.models.BlacklistedToken.objects` | دالة |
| `نينجا_توكين_بلاكليست_موديلس_بلاكليستيد_توكين_يد` | `ninja_jwt.token_blacklist.models.BlacklistedToken.id` | دالة |
| `نينجا_توكينس_اكسيس_توكين` | `ninja_jwt.tokens.AccessToken` | دالة |
| `نينجا_توكينس_بلاكليست_ميكسين` | `ninja_jwt.tokens.BlacklistMixin` | دالة |
| `نينجا_توكينس_بلاكليست_ميكسين_بلاكليست` | `ninja_jwt.tokens.BlacklistMixin.blacklist` | دالة |
| `نينجا_توكينس_بلاكليست_ميكسين_تشيك_بلاكليست` | `ninja_jwt.tokens.BlacklistMixin.check_blacklist` | دالة |
| `نينجا_توكينس_بلاكليست_ميكسين_فور_وسير` | `ninja_jwt.tokens.BlacklistMixin.for_user` | دالة |
| `نينجا_توكينس_بلاكليست_ميكسين_فيريفي` | `ninja_jwt.tokens.BlacklistMixin.verify` | دالة |
| `نينجا_توكينس_توكين` | `ninja_jwt.tokens.Token` | دالة |
| `نينجا_توكينس_توكين_تشيك_يكسب` | `ninja_jwt.tokens.Token.check_exp` | دالة |
| `نينجا_توكينس_توكين_جلب` | `ninja_jwt.tokens.Token.get` | دالة |
| `نينجا_توكينس_توكين_جلب_توكين_باكيند` | `ninja_jwt.tokens.Token.get_token_backend` | دالة |
| `نينجا_توكينس_توكين_ضبط_جتي` | `ninja_jwt.tokens.Token.set_jti` | دالة |
| `نينجا_توكينس_توكين_ضبط_يات` | `ninja_jwt.tokens.Token.set_iat` | دالة |
| `نينجا_توكينس_توكين_ضبط_يكسب` | `ninja_jwt.tokens.Token.set_exp` | دالة |
| `نينجا_توكينس_توكين_فور_وسير` | `ninja_jwt.tokens.Token.for_user` | دالة |
| `نينجا_توكينس_توكين_فيريفي` | `ninja_jwt.tokens.Token.verify` | دالة |
| `نينجا_توكينس_توكين_فيريفي_توكين_نوع` | `ninja_jwt.tokens.Token.verify_token_type` | دالة |
| `نينجا_توكينس_ريفريش_توكين` | `ninja_jwt.tokens.RefreshToken` | دالة |
| `نينجا_توكينس_منزلق_توكين` | `ninja_jwt.tokens.SlidingToken` | دالة |
| `نينجا_توكينس_ونتيبيد_توكين` | `ninja_jwt.tokens.UntypedToken` | دالة |
| `نينجا_توكينس_ونتيبيد_توكين_فيريفي_توكين_نوع` | `ninja_jwt.tokens.UntypedToken.verify_token_type` | دالة |
| `نينجا_راوتيرس_بلاكليست_بلاكليست_توكين` | `ninja_jwt.routers.blacklist.blacklist_token` | دالة |
| `نينجا_راوتيرس_فيريفي_فيريفي_توكين` | `ninja_jwt.routers.verify.verify_token` | دالة |
| `نينجا_راوتيرس_وبتين_ريفريش_توكين` | `ninja_jwt.routers.obtain.refresh_token` | دالة |
| `نينجا_راوتيرس_وبتين_ريفريش_توكين_منزلق` | `ninja_jwt.routers.obtain.refresh_token_sliding` | دالة |
| `نينجا_راوتيرس_وبتين_وبتين_توكين` | `ninja_jwt.routers.obtain.obtain_token` | دالة |
| `نينجا_راوتيرس_وبتين_وبتين_توكين_منزلق_توكين` | `ninja_jwt.routers.obtain.obtain_token_sliding_token` | دالة |
| `نينجا_ستشيما_اوث_وسير_ستشيما` | `ninja_jwt.schema.AuthUserSchema` | دالة |
| `نينجا_ستشيما_توكين_بلاكليست_ينبوت_ستشيما` | `ninja_jwt.schema.TokenBlacklistInputSchema` | دالة |
| `نينجا_ستشيما_توكين_بلاكليست_ينبوت_ستشيما_إلى_ريسبونس_ستشيما` | `ninja_jwt.schema.TokenBlacklistInputSchema.to_response_schema` | دالة |
| `نينجا_ستشيما_توكين_بلاكليست_ينبوت_ستشيما_جلب_ريسبونس_ستشيما` | `ninja_jwt.schema.TokenBlacklistInputSchema.get_response_schema` | دالة |
| `نينجا_ستشيما_توكين_بلاكليست_ينبوت_ستشيما_فاليدات_ستشيما` | `ninja_jwt.schema.TokenBlacklistInputSchema.validate_schema` | دالة |
| `نينجا_ستشيما_توكين_ريفريش_اوتبوت_ستشيما` | `ninja_jwt.schema.TokenRefreshOutputSchema` | دالة |
| `نينجا_ستشيما_توكين_ريفريش_اوتبوت_ستشيما_فاليدات_ستشيما` | `ninja_jwt.schema.TokenRefreshOutputSchema.validate_schema` | دالة |
| `نينجا_ستشيما_توكين_ريفريش_منزلق_اوتبوت_ستشيما` | `ninja_jwt.schema.TokenRefreshSlidingOutputSchema` | دالة |
| `نينجا_ستشيما_توكين_ريفريش_منزلق_اوتبوت_ستشيما_فاليدات_ستشيما` | `ninja_jwt.schema.TokenRefreshSlidingOutputSchema.validate_schema` | دالة |
| `نينجا_ستشيما_توكين_ريفريش_منزلق_ينبوت_ستشيما` | `ninja_jwt.schema.TokenRefreshSlidingInputSchema` | دالة |
| `نينجا_ستشيما_توكين_ريفريش_منزلق_ينبوت_ستشيما_جلب_ريسبونس_ستشيما` | `ninja_jwt.schema.TokenRefreshSlidingInputSchema.get_response_schema` | دالة |
| `نينجا_ستشيما_توكين_ريفريش_منزلق_ينبوت_ستشيما_فاليدات_ستشيما` | `ninja_jwt.schema.TokenRefreshSlidingInputSchema.validate_schema` | دالة |
| `نينجا_ستشيما_توكين_ريفريش_ينبوت_ستشيما` | `ninja_jwt.schema.TokenRefreshInputSchema` | دالة |
| `نينجا_ستشيما_توكين_ريفريش_ينبوت_ستشيما_جلب_ريسبونس_ستشيما` | `ninja_jwt.schema.TokenRefreshInputSchema.get_response_schema` | دالة |
| `نينجا_ستشيما_توكين_ريفريش_ينبوت_ستشيما_فاليدات_ستشيما` | `ninja_jwt.schema.TokenRefreshInputSchema.validate_schema` | دالة |
| `نينجا_ستشيما_توكين_فيريفي_ينبوت_ستشيما` | `ninja_jwt.schema.TokenVerifyInputSchema` | دالة |
| `نينجا_ستشيما_توكين_فيريفي_ينبوت_ستشيما_إلى_ريسبونس_ستشيما` | `ninja_jwt.schema.TokenVerifyInputSchema.to_response_schema` | دالة |
| `نينجا_ستشيما_توكين_فيريفي_ينبوت_ستشيما_جلب_ريسبونس_ستشيما` | `ninja_jwt.schema.TokenVerifyInputSchema.get_response_schema` | دالة |
| `نينجا_ستشيما_توكين_فيريفي_ينبوت_ستشيما_فاليدات_ستشيما` | `ninja_jwt.schema.TokenVerifyInputSchema.validate_schema` | دالة |
| `نينجا_ستشيما_توكين_وبتين_زوج_اوتبوت_ستشيما` | `ninja_jwt.schema.TokenObtainPairOutputSchema` | دالة |
| `نينجا_ستشيما_توكين_وبتين_زوج_ينبوت_ستشيما` | `ninja_jwt.schema.TokenObtainPairInputSchema` | دالة |
| `نينجا_ستشيما_توكين_وبتين_زوج_ينبوت_ستشيما_جلب_توكين` | `ninja_jwt.schema.TokenObtainPairInputSchema.get_token` | دالة |
| `نينجا_ستشيما_توكين_وبتين_زوج_ينبوت_ستشيما_جلب_ريسبونس_ستشيما` | `ninja_jwt.schema.TokenObtainPairInputSchema.get_response_schema` | دالة |
| `نينجا_ستشيما_توكين_وبتين_منزلق_اوتبوت_ستشيما` | `ninja_jwt.schema.TokenObtainSlidingOutputSchema` | دالة |
| `نينجا_ستشيما_توكين_وبتين_منزلق_ينبوت_ستشيما` | `ninja_jwt.schema.TokenObtainSlidingInputSchema` | دالة |
| `نينجا_ستشيما_توكين_وبتين_منزلق_ينبوت_ستشيما_جلب_توكين` | `ninja_jwt.schema.TokenObtainSlidingInputSchema.get_token` | دالة |
| `نينجا_ستشيما_توكين_وبتين_منزلق_ينبوت_ستشيما_جلب_ريسبونس_ستشيما` | `ninja_jwt.schema.TokenObtainSlidingInputSchema.get_response_schema` | دالة |
| `نينجا_ستشيما_توكين_وبتين_ينبوت_ستشيما_أساس` | `ninja_jwt.schema.TokenObtainInputSchemaBase` | دالة |
| `نينجا_ستشيما_توكين_ينبوت_ستشيما_ميكسين` | `ninja_jwt.schema.TokenInputSchemaMixin` | دالة |
| `نينجا_ستشيما_توكين_ينبوت_ستشيما_ميكسين_اوتبوت_ستشيما` | `ninja_jwt.schema.TokenInputSchemaMixin.output_schema` | دالة |
| `نينجا_ستشيما_توكين_ينبوت_ستشيما_ميكسين_اوثينتيكات` | `ninja_jwt.schema.TokenInputSchemaMixin.authenticate` | دالة |
| `نينجا_ستشيما_توكين_ينبوت_ستشيما_ميكسين_تشيك_وسير_اوثينتيكاتيون_رول` | `ninja_jwt.schema.TokenInputSchemaMixin.check_user_authentication_rule` | دالة |
| `نينجا_ستشيما_توكين_ينبوت_ستشيما_ميكسين_جلب_توكين` | `ninja_jwt.schema.TokenInputSchemaMixin.get_token` | دالة |
| `نينجا_ستشيما_توكين_ينبوت_ستشيما_ميكسين_فاليدات_قيم` | `ninja_jwt.schema.TokenInputSchemaMixin.validate_values` | دالة |
| `نينجا_ستشيما_ستشيما_ينبوت_سيرفيك` | `ninja_jwt.schema.SchemaInputService` | دالة |
| `نينجا_ستشيما_ستشيما_ينبوت_سيرفيك_جلب_ريكويست` | `ninja_jwt.schema.SchemaInputService.get_request` | دالة |
| `نينجا_ستشيما_ستشيما_ينبوت_سيرفيك_جلب_قيم` | `ninja_jwt.schema.SchemaInputService.get_values` | دالة |
| `نينجا_ستشيما_كونترول_ستشيما_كونترول` | `ninja_jwt.schema_control.SchemaControl` | دالة |
| `نينجا_ستشيما_كونترول_ستشيما_كونترول_فاليدات_نوع` | `ninja_jwt.schema_control.SchemaControl.validate_type` | دالة |
| `نينجا_ستشيما_ينبوت_ستشيما_ميكسين` | `ninja_jwt.schema.InputSchemaMixin` | دالة |
| `نينجا_ستشيما_ينبوت_ستشيما_ميكسين_إلى_ريسبونس_ستشيما` | `ninja_jwt.schema.InputSchemaMixin.to_response_schema` | دالة |
| `نينجا_ستشيما_ينبوت_ستشيما_ميكسين_جلب_ريسبونس_ستشيما` | `ninja_jwt.schema.InputSchemaMixin.get_response_schema` | دالة |
| `نينجا_سيتينجس_ريلود_ابي_سيتينجس` | `ninja_jwt.settings.reload_api_settings` | دالة |
| `نينجا_سيتينجس_نينجا_JWT_سيتينجس` | `ninja_jwt.settings.NinjaJWTSettings` | دالة |
| `نينجا_سيتينجس_نينجا_JWT_وسير_ديفينيد_سيتينجس_مابير` | `ninja_jwt.settings.NinjaJWTUserDefinedSettingsMapper` | دالة |
| `نينجا_كومبات_ريموفيد_ين_دجانجو_20_وارنينج` | `ninja_jwt.compat.RemovedInDjango20Warning` | دالة |
| `نينجا_كومبات_كالابل_منطقي` | `ninja_jwt.compat.CallableBool` | دالة |
| `نينجا_كونترولير_اسينك_توكين_بلاك_قائمة_كونترولير` | `ninja_jwt.controller.AsyncTokenBlackListController` | دالة |
| `نينجا_كونترولير_اسينك_توكين_بلاك_قائمة_كونترولير_بلاكليست_توكين` | `ninja_jwt.controller.AsyncTokenBlackListController.blacklist_token` | دالة |
| `نينجا_كونترولير_اسينك_توكين_فيريفيكاتيون_كونترولير` | `ninja_jwt.controller.AsyncTokenVerificationController` | دالة |
| `نينجا_كونترولير_اسينك_توكين_فيريفيكاتيون_كونترولير_فيريفي_توكين` | `ninja_jwt.controller.AsyncTokenVerificationController.verify_token` | دالة |
| `نينجا_كونترولير_اسينك_توكين_وبتين_زوج_كونترولير` | `ninja_jwt.controller.AsyncTokenObtainPairController` | دالة |
| `نينجا_كونترولير_اسينك_توكين_وبتين_زوج_كونترولير_ريفريش_توكين` | `ninja_jwt.controller.AsyncTokenObtainPairController.refresh_token` | دالة |
| `نينجا_كونترولير_اسينك_توكين_وبتين_زوج_كونترولير_وبتين_توكين` | `ninja_jwt.controller.AsyncTokenObtainPairController.obtain_token` | دالة |
| `نينجا_كونترولير_اسينك_توكين_وبتين_منزلق_كونترولير` | `ninja_jwt.controller.AsyncTokenObtainSlidingController` | دالة |
| `نينجا_كونترولير_اسينك_توكين_وبتين_منزلق_كونترولير_ريفريش_توكين` | `ninja_jwt.controller.AsyncTokenObtainSlidingController.refresh_token` | دالة |
| `نينجا_كونترولير_اسينك_توكين_وبتين_منزلق_كونترولير_وبتين_توكين` | `ninja_jwt.controller.AsyncTokenObtainSlidingController.obtain_token` | دالة |
| `نينجا_كونترولير_اسينك_نينجا_JWT_افتراضي_كونترولير` | `ninja_jwt.controller.AsyncNinjaJWTDefaultController` | دالة |
| `نينجا_كونترولير_اسينك_نينجا_JWT_منزلق_كونترولير` | `ninja_jwt.controller.AsyncNinjaJWTSlidingController` | دالة |
| `نينجا_كونترولير_توكين_بلاك_قائمة_كونترولير` | `ninja_jwt.controller.TokenBlackListController` | دالة |
| `نينجا_كونترولير_توكين_بلاك_قائمة_كونترولير_بلاكليست_توكين` | `ninja_jwt.controller.TokenBlackListController.blacklist_token` | دالة |
| `نينجا_كونترولير_توكين_فيريفيكاتيون_كونترولير` | `ninja_jwt.controller.TokenVerificationController` | دالة |
| `نينجا_كونترولير_توكين_فيريفيكاتيون_كونترولير_فيريفي_توكين` | `ninja_jwt.controller.TokenVerificationController.verify_token` | دالة |
| `نينجا_كونترولير_توكين_وبتين_زوج_كونترولير` | `ninja_jwt.controller.TokenObtainPairController` | دالة |
| `نينجا_كونترولير_توكين_وبتين_زوج_كونترولير_ريفريش_توكين` | `ninja_jwt.controller.TokenObtainPairController.refresh_token` | دالة |
| `نينجا_كونترولير_توكين_وبتين_زوج_كونترولير_وبتين_توكين` | `ninja_jwt.controller.TokenObtainPairController.obtain_token` | دالة |
| `نينجا_كونترولير_توكين_وبتين_منزلق_كونترولير` | `ninja_jwt.controller.TokenObtainSlidingController` | دالة |
| `نينجا_كونترولير_توكين_وبتين_منزلق_كونترولير_ريفريش_توكين` | `ninja_jwt.controller.TokenObtainSlidingController.refresh_token` | دالة |
| `نينجا_كونترولير_توكين_وبتين_منزلق_كونترولير_وبتين_توكين` | `ninja_jwt.controller.TokenObtainSlidingController.obtain_token` | دالة |
| `نينجا_كونترولير_نينجا_JWT_افتراضي_كونترولير` | `ninja_jwt.controller.NinjaJWTDefaultController` | دالة |
| `نينجا_كونترولير_نينجا_JWT_منزلق_كونترولير` | `ninja_jwt.controller.NinjaJWTSlidingController` | دالة |
| `نينجا_موديلس_توكين_وسير` | `ninja_jwt.models.TokenUser` | دالة |
| `نينجا_موديلس_توكين_وسير_احذف` | `ninja_jwt.models.TokenUser.delete` | دالة |
| `نينجا_موديلس_توكين_وسير_بك` | `ninja_jwt.models.TokenUser.pk` | دالة |
| `نينجا_موديلس_توكين_وسير_تشيك_باسورد` | `ninja_jwt.models.TokenUser.check_password` | دالة |
| `نينجا_موديلس_توكين_وسير_جلب_جمّع_بيرميسيونس` | `ninja_jwt.models.TokenUser.get_group_permissions` | دالة |
| `نينجا_موديلس_توكين_وسير_جلب_كل_بيرميسيونس` | `ninja_jwt.models.TokenUser.get_all_permissions` | دالة |
| `نينجا_موديلس_توكين_وسير_جلب_وسيرنام` | `ninja_jwt.models.TokenUser.get_username` | دالة |
| `نينجا_موديلس_توكين_وسير_ساف` | `ninja_jwt.models.TokenUser.save` | دالة |
| `نينجا_موديلس_توكين_وسير_ضبط_باسورد` | `ninja_jwt.models.TokenUser.set_password` | دالة |
| `نينجا_موديلس_توكين_وسير_هل_ستاف` | `ninja_jwt.models.TokenUser.is_staff` | دالة |
| `نينجا_موديلس_توكين_وسير_هل_سوبيروسير` | `ninja_jwt.models.TokenUser.is_superuser` | دالة |
| `نينجا_موديلس_توكين_وسير_وسيرنام` | `ninja_jwt.models.TokenUser.username` | دالة |
| `نينجا_موديلس_توكين_وسير_يد` | `ninja_jwt.models.TokenUser.id` | دالة |
| `نينجا_موديلس_توكين_وسير_يملك_بيرم` | `ninja_jwt.models.TokenUser.has_perm` | دالة |
| `نينجا_موديلس_توكين_وسير_يملك_بيرمس` | `ninja_jwt.models.TokenUser.has_perms` | دالة |
| `نينجا_موديلس_توكين_وسير_يملك_مودول_بيرمس` | `ninja_jwt.models.TokenUser.has_module_perms` | دالة |
| `نينجا_وتيلس_اوار_وتكنو` | `ninja_jwt.utils.aware_utcnow` | دالة |
| `نينجا_وتيلس_تاريخ_ووقت_إلى_يبوتش` | `ninja_jwt.utils.datetime_to_epoch` | دالة |
| `نينجا_وتيلس_تاريخ_ووقت_فروم_يبوتش` | `ninja_jwt.utils.datetime_from_epoch` | دالة |
| `نينجا_وتيلس_توكين_خطأ` | `ninja_jwt.utils.token_error` | دالة |
| `نينجا_وتيلس_فورمات_كسول` | `ninja_jwt.utils.format_lazy` | دالة |
| `نينجا_وتيلس_ماك_وتك` | `ninja_jwt.utils.make_utc` | دالة |
| `نينجا_وتيلس_يمبورت_كالابل` | `ninja_jwt.utils.import_callable` | دالة |
| `نينجا_يكسيبتيونس_اوثينتيكاتيون_فيليد` | `ninja_jwt.exceptions.AuthenticationFailed` | دالة |
| `نينجا_يكسيبتيونس_توكين_باكيند_خطأ` | `ninja_jwt.exceptions.TokenBackendError` | دالة |
| `نينجا_يكسيبتيونس_توكين_خطأ` | `ninja_jwt.exceptions.TokenError` | دالة |
| `نينجا_يكسيبتيونس_ديتيل_قاموس_ميكسين` | `ninja_jwt.exceptions.DetailDictMixin` | دالة |
| `نينجا_يكسيبتيونس_فاليداتيون_خطأ` | `ninja_jwt.exceptions.ValidationError` | دالة |
| `نينجا_يكسيبتيونس_ينفاليد_توكين` | `ninja_jwt.exceptions.InvalidToken` | دالة |
| `نينجا_باكيندس_JWK_كلينت_افيلابل` | `ninja_jwt.backends.JWK_CLIENT_AVAILABLE` | ثابت |
| `نينجا_ستشيما_كونترول_TYPE_تشيكينج` | `ninja_jwt.schema_control.TYPE_CHECKING` | ثابت |
