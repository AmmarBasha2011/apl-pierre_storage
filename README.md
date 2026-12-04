# مكتبة pierre_storage للغة APL

مكتبة pierre_storage للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pierre_storage`.

## التثبيت

```
عمار مكتبة تحميل pierre_storage
```

أو من داخل مشروعك:

```apl
استورد pierre_storage
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pierre_storage`، فلازم تكون متسطبة:

```
pip install pierre-storage
```

## الكلمات اللي بتضيفها

**208 عنصراً عربياً** (الدوال: 179، الثوابت: 29).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بير_ستوراج_أنواع_إنشاء_برانتش_نتيجة` | `pierre_storage.types.CreateBranchResult` | دالة |
| `بير_ستوراج_أنواع_إنشاء_تاج_نتيجة` | `pierre_storage.types.CreateTagResult` | دالة |
| `بير_ستوراج_أنواع_إنشاء_جيت_كريدينتيال_نتيجة` | `pierre_storage.types.CreateGitCredentialResult` | دالة |
| `بير_ستوراج_أنواع_إنشاء_كوميت_خيارات` | `pierre_storage.types.CreateCommitOptions` | دالة |
| `بير_ستوراج_أنواع_احذف_برانتش_نتيجة` | `pierre_storage.types.DeleteBranchResult` | دالة |
| `بير_ستوراج_أنواع_احذف_تاج_نتيجة` | `pierre_storage.types.DeleteTagResult` | دالة |
| `بير_ستوراج_أنواع_احذف_ريبو_نتيجة` | `pierre_storage.types.DeleteRepoResult` | دالة |
| `بير_ستوراج_أنواع_بارسيد_ويبهوك_سيجناتور` | `pierre_storage.types.ParsedWebhookSignature` | دالة |
| `بير_ستوراج_أنواع_برانتش_معلومات` | `pierre_storage.types.BranchInfo` | دالة |
| `بير_ستوراج_أنواع_بريفيو_ميرج_بلوب` | `pierre_storage.types.PreviewMergeBlob` | دالة |
| `بير_ستوراج_أنواع_بريفيو_ميرج_فيلتيريد_كونفليكت` | `pierre_storage.types.PreviewMergeFilteredConflict` | دالة |
| `بير_ستوراج_أنواع_بريفيو_ميرج_كونفليكت` | `pierre_storage.types.PreviewMergeConflict` | دالة |
| `بير_ستوراج_أنواع_بريفيو_ميرج_نتيجة` | `pierre_storage.types.PreviewMergeResult` | دالة |
| `بير_ستوراج_أنواع_بلام_سطر` | `pierre_storage.types.BlameLine` | دالة |
| `بير_ستوراج_أنواع_بلام_نتيجة` | `pierre_storage.types.BlameResult` | دالة |
| `بير_ستوراج_أنواع_بوبليك_جيت_هوب_أساس_ريبو_اوث` | `pierre_storage.types.PublicGitHubBaseRepoAuth` | دالة |
| `بير_ستوراج_أنواع_تاج_معلومات` | `pierre_storage.types.TagInfo` | دالة |
| `بير_ستوراج_أنواع_تري_ينتري` | `pierre_storage.types.TreeEntry` | دالة |
| `بير_ستوراج_أنواع_جريب_ريبو_معلومات` | `pierre_storage.types.GrepRepoInfo` | دالة |
| `بير_ستوراج_أنواع_جريب_سطر` | `pierre_storage.types.GrepLine` | دالة |
| `بير_ستوراج_أنواع_جريب_كويري_نتيجة` | `pierre_storage.types.GrepQueryResult` | دالة |
| `بير_ستوراج_أنواع_جريب_ملف_طابق` | `pierre_storage.types.GrepFileMatch` | دالة |
| `بير_ستوراج_أنواع_جريب_نتيجة` | `pierre_storage.types.GrepResult` | دالة |
| `بير_ستوراج_أنواع_جلب_برانتش_ديف_نتيجة` | `pierre_storage.types.GetBranchDiffResult` | دالة |
| `بير_ستوراج_أنواع_جلب_كوميت_ديف_نتيجة` | `pierre_storage.types.GetCommitDiffResult` | دالة |
| `بير_ستوراج_أنواع_جلب_كوميت_نتيجة` | `pierre_storage.types.GetCommitResult` | دالة |
| `بير_ستوراج_أنواع_جيت_ستوراج_خيارات` | `pierre_storage.types.GitStorageOptions` | دالة |
| `بير_ستوراج_أنواع_جيت_كريدينتيال` | `pierre_storage.types.GitCredential` | دالة |
| `بير_ستوراج_أنواع_جيت_ملف_نمط` | `pierre_storage.types.GitFileMode` | دالة |
| `بير_ستوراج_أنواع_جيت_هوب_أساس_ريبو` | `pierre_storage.types.GitHubBaseRepo` | دالة |
| `بير_ستوراج_أنواع_جينيريك_جيت_أساس_ريبو` | `pierre_storage.types.GenericGitBaseRepo` | دالة |
| `بير_ستوراج_أنواع_ديف_إحصاءات` | `pierre_storage.types.DiffStats` | دالة |
| `بير_ستوراج_أنواع_ديف_ملف_حالة` | `pierre_storage.types.DiffFileState` | دالة |
| `بير_ستوراج_أنواع_ريبو` | `pierre_storage.types.Repo` | دالة |
| `بير_ستوراج_أنواع_ريبو_أساس_معلومات` | `pierre_storage.types.RepoBaseInfo` | دالة |
| `بير_ستوراج_أنواع_ريبو_ألحق_نوت` | `pierre_storage.types.Repo.append_note` | دالة |
| `بير_ستوراج_أنواع_ريبو_إنشاء_برانتش` | `pierre_storage.types.Repo.create_branch` | دالة |
| `بير_ستوراج_أنواع_ريبو_إنشاء_تاج` | `pierre_storage.types.Repo.create_tag` | دالة |
| `بير_ستوراج_أنواع_ريبو_إنشاء_كوميت` | `pierre_storage.types.Repo.create_commit` | دالة |
| `بير_ستوراج_أنواع_ريبو_إنشاء_كوميت_فروم_ديف` | `pierre_storage.types.Repo.create_commit_from_diff` | دالة |
| `بير_ستوراج_أنواع_ريبو_إنشاء_نوت` | `pierre_storage.types.Repo.create_note` | دالة |
| `بير_ستوراج_أنواع_ريبو_احذف_برانتش` | `pierre_storage.types.Repo.delete_branch` | دالة |
| `بير_ستوراج_أنواع_ريبو_احذف_تاج` | `pierre_storage.types.Repo.delete_tag` | دالة |
| `بير_ستوراج_أنواع_ريبو_احذف_نوت` | `pierre_storage.types.Repo.delete_note` | دالة |
| `بير_ستوراج_أنواع_ريبو_بروموت_يفيميرال_برانتش` | `pierre_storage.types.Repo.promote_ephemeral_branch` | دالة |
| `بير_ستوراج_أنواع_ريبو_بريفيو_ميرج` | `pierre_storage.types.Repo.preview_merge` | دالة |
| `بير_ستوراج_أنواع_ريبو_بول_وبستريم` | `pierre_storage.types.Repo.pull_upstream` | دالة |
| `بير_ستوراج_أنواع_ريبو_جريب` | `pierre_storage.types.Repo.grep` | دالة |
| `بير_ستوراج_أنواع_ريبو_جلب_ارتشيف_تدفق` | `pierre_storage.types.Repo.get_archive_stream` | دالة |
| `بير_ستوراج_أنواع_ريبو_جلب_برانتش_ديف` | `pierre_storage.types.Repo.get_branch_diff` | دالة |
| `بير_ستوراج_أنواع_ريبو_جلب_بلام` | `pierre_storage.types.Repo.get_blame` | دالة |
| `بير_ستوراج_أنواع_ريبو_جلب_ريموت_ورل` | `pierre_storage.types.Repo.get_remote_url` | دالة |
| `بير_ستوراج_أنواع_ريبو_جلب_كوميت` | `pierre_storage.types.Repo.get_commit` | دالة |
| `بير_ستوراج_أنواع_ريبو_جلب_كوميت_ديف` | `pierre_storage.types.Repo.get_commit_diff` | دالة |
| `بير_ستوراج_أنواع_ريبو_جلب_ملف_تدفق` | `pierre_storage.types.Repo.get_file_stream` | دالة |
| `بير_ستوراج_أنواع_ريبو_جلب_نوت` | `pierre_storage.types.Repo.get_note` | دالة |
| `بير_ستوراج_أنواع_ريبو_جلب_يفيميرال_ريموت_ورل` | `pierre_storage.types.Repo.get_ephemeral_remote_url` | دالة |
| `بير_ستوراج_أنواع_ريبو_جلب_يمبورت_ريموت_ورل` | `pierre_storage.types.Repo.get_import_remote_url` | دالة |
| `بير_ستوراج_أنواع_ريبو_رأس_ملف` | `pierre_storage.types.Repo.head_file` | دالة |
| `بير_ستوراج_أنواع_ريبو_ريستور_كوميت` | `pierre_storage.types.Repo.restore_commit` | دالة |
| `بير_ستوراج_أنواع_ريبو_قائمة_برانتشيس` | `pierre_storage.types.Repo.list_branches` | دالة |
| `بير_ستوراج_أنواع_ريبو_قائمة_تاجس` | `pierre_storage.types.Repo.list_tags` | دالة |
| `بير_ستوراج_أنواع_ريبو_قائمة_فيليس` | `pierre_storage.types.Repo.list_files` | دالة |
| `بير_ستوراج_أنواع_ريبو_قائمة_فيليس_ويث_ميتاداتا` | `pierre_storage.types.Repo.list_files_with_metadata` | دالة |
| `بير_ستوراج_أنواع_ريبو_قائمة_كوميتس` | `pierre_storage.types.Repo.list_commits` | دالة |
| `بير_ستوراج_أنواع_ريبو_قائمة_نوتيس_ريفس` | `pierre_storage.types.Repo.list_notes_refs` | دالة |
| `بير_ستوراج_أنواع_ريبو_معلومات` | `pierre_storage.types.RepoInfo` | دالة |
| `بير_ستوراج_أنواع_ريبو_ميرج` | `pierre_storage.types.Repo.merge` | دالة |
| `بير_ستوراج_أنواع_ريستور_كوميت_نتيجة` | `pierre_storage.types.RestoreCommitResult` | دالة |
| `بير_ستوراج_أنواع_ريف_بوليسي` | `pierre_storage.types.RefPolicy` | دالة |
| `بير_ستوراج_أنواع_ريف_حدّث` | `pierre_storage.types.RefUpdate` | دالة |
| `بير_ستوراج_أنواع_فورك_أساس_ريبو` | `pierre_storage.types.ForkBaseRepo` | دالة |
| `بير_ستوراج_أنواع_فيلتيريد_ملف` | `pierre_storage.types.FilteredFile` | دالة |
| `بير_ستوراج_أنواع_قائمة_برانتشيس_نتيجة` | `pierre_storage.types.ListBranchesResult` | دالة |
| `بير_ستوراج_أنواع_قائمة_تاجس_نتيجة` | `pierre_storage.types.ListTagsResult` | دالة |
| `بير_ستوراج_أنواع_قائمة_ريبوس_نتيجة` | `pierre_storage.types.ListReposResult` | دالة |
| `بير_ستوراج_أنواع_قائمة_فيليس_نتيجة` | `pierre_storage.types.ListFilesResult` | دالة |
| `بير_ستوراج_أنواع_قائمة_فيليس_ويث_ميتاداتا_نتيجة` | `pierre_storage.types.ListFilesWithMetadataResult` | دالة |
| `بير_ستوراج_أنواع_قائمة_كوميتس_نتيجة` | `pierre_storage.types.ListCommitsResult` | دالة |
| `بير_ستوراج_أنواع_قائمة_نوتيس_ريفس_نتيجة` | `pierre_storage.types.ListNotesRefsResult` | دالة |
| `بير_ستوراج_أنواع_كوميت_بويلدير` | `pierre_storage.types.CommitBuilder` | دالة |
| `بير_ستوراج_أنواع_كوميت_بويلدير_أضف_ملف` | `pierre_storage.types.CommitBuilder.add_file` | دالة |
| `بير_ستوراج_أنواع_كوميت_بويلدير_أضف_ملف_فروم_نص` | `pierre_storage.types.CommitBuilder.add_file_from_string` | دالة |
| `بير_ستوراج_أنواع_كوميت_بويلدير_احذف_مسار` | `pierre_storage.types.CommitBuilder.delete_path` | دالة |
| `بير_ستوراج_أنواع_كوميت_بويلدير_سيند` | `pierre_storage.types.CommitBuilder.send` | دالة |
| `بير_ستوراج_أنواع_كوميت_سيجناتور` | `pierre_storage.types.CommitSignature` | دالة |
| `بير_ستوراج_أنواع_كوميت_معلومات` | `pierre_storage.types.CommitInfo` | دالة |
| `بير_ستوراج_أنواع_كوميت_ميتاداتا` | `pierre_storage.types.CommitMetadata` | دالة |
| `بير_ستوراج_أنواع_كوميت_نتيجة` | `pierre_storage.types.CommitResult` | دالة |
| `بير_ستوراج_أنواع_ملف_ديف` | `pierre_storage.types.FileDiff` | دالة |
| `بير_ستوراج_أنواع_ملف_ريكويست_هيديرس` | `pierre_storage.types.FileRequestHeaders` | دالة |
| `بير_ستوراج_أنواع_ملف_ميتاداتا` | `pierre_storage.types.FileMetadata` | دالة |
| `بير_ستوراج_أنواع_ملف_ويث_ميتاداتا` | `pierre_storage.types.FileWithMetadata` | دالة |
| `بير_ستوراج_أنواع_ميرج_برانتشيس_خيارات` | `pierre_storage.types.MergeBranchesOptions` | دالة |
| `بير_ستوراج_أنواع_ميرج_برانتشيس_نتيجة` | `pierre_storage.types.MergeBranchesResult` | دالة |
| `بير_ستوراج_أنواع_ميرج_تارجيت_نتيجة` | `pierre_storage.types.MergeTargetResult` | دالة |
| `بير_ستوراج_أنواع_ميرج_ساورك_نتيجة` | `pierre_storage.types.MergeSourceResult` | دالة |
| `بير_ستوراج_أنواع_نوت_اقرأ_نتيجة` | `pierre_storage.types.NoteReadResult` | دالة |
| `بير_ستوراج_أنواع_نوت_اكتب_نتيجة` | `pierre_storage.types.NoteWriteResult` | دالة |
| `بير_ستوراج_أنواع_نوت_اكتب_نتيجة_بيلود` | `pierre_storage.types.NoteWriteResultPayload` | دالة |
| `بير_ستوراج_أنواع_نوتيس_ريف_معلومات` | `pierre_storage.types.NotesRefInfo` | دالة |
| `بير_ستوراج_أنواع_ويبهوك_بوش_يفينت` | `pierre_storage.types.WebhookPushEvent` | دالة |
| `بير_ستوراج_أنواع_ويبهوك_فاليداتيون_خيارات` | `pierre_storage.types.WebhookValidationOptions` | دالة |
| `بير_ستوراج_أنواع_ويبهوك_فاليداتيون_نتيجة` | `pierre_storage.types.WebhookValidationResult` | دالة |
| `بير_ستوراج_أنواع_ويبهوك_ونكنون_يفينت` | `pierre_storage.types.WebhookUnknownEvent` | دالة |
| `بير_ستوراج_اوث_جينيرات_جوت` | `pierre_storage.auth.generate_jwt` | دالة |
| `بير_ستوراج_اوث_ينكود_ريفس_كليم` | `pierre_storage.auth.encode_refs_claim` | دالة |
| `بير_ستوراج_ريبو_بارس_ملف_ميتاداتا_هيديرس` | `pierre_storage.repo.parse_file_metadata_headers` | دالة |
| `بير_ستوراج_ريبو_بويلد_كونديتيونال_هيديرس` | `pierre_storage.repo.build_conditional_headers` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل` | `pierre_storage.repo.RepoImpl` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_ألحق_نوت` | `pierre_storage.repo.RepoImpl.append_note` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_إنشاء_برانتش` | `pierre_storage.repo.RepoImpl.create_branch` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_إنشاء_تاج` | `pierre_storage.repo.RepoImpl.create_tag` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_إنشاء_كوميت` | `pierre_storage.repo.RepoImpl.create_commit` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_إنشاء_كوميت_فروم_ديف` | `pierre_storage.repo.RepoImpl.create_commit_from_diff` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_إنشاء_نوت` | `pierre_storage.repo.RepoImpl.create_note` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_احذف_برانتش` | `pierre_storage.repo.RepoImpl.delete_branch` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_احذف_تاج` | `pierre_storage.repo.RepoImpl.delete_tag` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_احذف_نوت` | `pierre_storage.repo.RepoImpl.delete_note` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_بروموت_يفيميرال_برانتش` | `pierre_storage.repo.RepoImpl.promote_ephemeral_branch` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_بريفيو_ميرج` | `pierre_storage.repo.RepoImpl.preview_merge` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_بول_وبستريم` | `pierre_storage.repo.RepoImpl.pull_upstream` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_جريب` | `pierre_storage.repo.RepoImpl.grep` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_جلب_ارتشيف_تدفق` | `pierre_storage.repo.RepoImpl.get_archive_stream` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_جلب_برانتش_ديف` | `pierre_storage.repo.RepoImpl.get_branch_diff` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_جلب_بلام` | `pierre_storage.repo.RepoImpl.get_blame` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_جلب_ريموت_ورل` | `pierre_storage.repo.RepoImpl.get_remote_url` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_جلب_كوميت` | `pierre_storage.repo.RepoImpl.get_commit` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_جلب_كوميت_ديف` | `pierre_storage.repo.RepoImpl.get_commit_diff` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_جلب_ملف_تدفق` | `pierre_storage.repo.RepoImpl.get_file_stream` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_جلب_نوت` | `pierre_storage.repo.RepoImpl.get_note` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_جلب_يفيميرال_ريموت_ورل` | `pierre_storage.repo.RepoImpl.get_ephemeral_remote_url` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_جلب_يمبورت_ريموت_ورل` | `pierre_storage.repo.RepoImpl.get_import_remote_url` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_رأس_ملف` | `pierre_storage.repo.RepoImpl.head_file` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_ريستور_كوميت` | `pierre_storage.repo.RepoImpl.restore_commit` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_قائمة_برانتشيس` | `pierre_storage.repo.RepoImpl.list_branches` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_قائمة_تاجس` | `pierre_storage.repo.RepoImpl.list_tags` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_قائمة_فيليس` | `pierre_storage.repo.RepoImpl.list_files` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_قائمة_فيليس_ويث_ميتاداتا` | `pierre_storage.repo.RepoImpl.list_files_with_metadata` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_قائمة_كوميتس` | `pierre_storage.repo.RepoImpl.list_commits` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_قائمة_نوتيس_ريفس` | `pierre_storage.repo.RepoImpl.list_notes_refs` | دالة |
| `بير_ستوراج_ريبو_ريبو_يمبل_ميرج` | `pierre_storage.repo.RepoImpl.merge` | دالة |
| `بير_ستوراج_ريبو_ريسولف_ينفوكاتيون_مدة_حياة_ثوانٍ` | `pierre_storage.repo.resolve_invocation_ttl_seconds` | دالة |
| `بير_ستوراج_ريبو_ستريمينج_ريسبونس` | `pierre_storage.repo.StreamingResponse` | دالة |
| `بير_ستوراج_ريبو_ستريمينج_ريسبونس_اكلوس` | `pierre_storage.repo.StreamingResponse.aclose` | دالة |
| `بير_ستوراج_ريبو_نورماليز_ديف_حالة` | `pierre_storage.repo.normalize_diff_state` | دالة |
| `بير_ستوراج_ريبو_نورماليز_وبتيونال_ريف` | `pierre_storage.repo.normalize_optional_ref` | دالة |
| `بير_ستوراج_ريبو_نورماليز_وبتيونال_سيجناتور` | `pierre_storage.repo.normalize_optional_signature` | دالة |
| `بير_ستوراج_ريبو_نورماليز_وبتيونال_نص` | `pierre_storage.repo.normalize_optional_string` | دالة |
| `بير_ستوراج_فيرسيون_جلب_وسير_اجينت` | `pierre_storage.version.get_user_agent` | دالة |
| `بير_ستوراج_كلينت_إنشاء_كلينت` | `pierre_storage.client.create_client` | دالة |
| `بير_ستوراج_كلينت_جيت_ستوراج` | `pierre_storage.client.GitStorage` | دالة |
| `بير_ستوراج_كلينت_جيت_ستوراج_إنشاء_جيت_كريدينتيال` | `pierre_storage.client.GitStorage.create_git_credential` | دالة |
| `بير_ستوراج_كلينت_جيت_ستوراج_إنشاء_ريبو` | `pierre_storage.client.GitStorage.create_repo` | دالة |
| `بير_ستوراج_كلينت_جيت_ستوراج_احذف_جيت_كريدينتيال` | `pierre_storage.client.GitStorage.delete_git_credential` | دالة |
| `بير_ستوراج_كلينت_جيت_ستوراج_احذف_ريبو` | `pierre_storage.client.GitStorage.delete_repo` | دالة |
| `بير_ستوراج_كلينت_جيت_ستوراج_جد_واحد` | `pierre_storage.client.GitStorage.find_one` | دالة |
| `بير_ستوراج_كلينت_جيت_ستوراج_جلب_إعداد` | `pierre_storage.client.GitStorage.get_config` | دالة |
| `بير_ستوراج_كلينت_جيت_ستوراج_جلب_افتراضي_ابي_أساس_ورل` | `pierre_storage.client.GitStorage.get_default_api_base_url` | دالة |
| `بير_ستوراج_كلينت_جيت_ستوراج_جلب_افتراضي_ستوراج_أساس_ورل` | `pierre_storage.client.GitStorage.get_default_storage_base_url` | دالة |
| `بير_ستوراج_كلينت_جيت_ستوراج_حدّث_جيت_كريدينتيال` | `pierre_storage.client.GitStorage.update_git_credential` | دالة |
| `بير_ستوراج_كلينت_جيت_ستوراج_ريبو` | `pierre_storage.client.GitStorage.repo` | دالة |
| `بير_ستوراج_كلينت_جيت_ستوراج_قائمة_ريبوس` | `pierre_storage.client.GitStorage.list_repos` | دالة |
| `بير_ستوراج_كوميت_ريسولف_كوميت_مدة_حياة_ثوانٍ` | `pierre_storage.commit.resolve_commit_ttl_seconds` | دالة |
| `بير_ستوراج_كوميت_سيند_ديف_كوميت_ريكويست` | `pierre_storage.commit.send_diff_commit_request` | دالة |
| `بير_ستوراج_كوميت_كوميت_بويلدير_يمبل` | `pierre_storage.commit.CommitBuilderImpl` | دالة |
| `بير_ستوراج_كوميت_كوميت_بويلدير_يمبل_أضف_ملف` | `pierre_storage.commit.CommitBuilderImpl.add_file` | دالة |
| `بير_ستوراج_كوميت_كوميت_بويلدير_يمبل_أضف_ملف_فروم_نص` | `pierre_storage.commit.CommitBuilderImpl.add_file_from_string` | دالة |
| `بير_ستوراج_كوميت_كوميت_بويلدير_يمبل_احذف_مسار` | `pierre_storage.commit.CommitBuilderImpl.delete_path` | دالة |
| `بير_ستوراج_كوميت_كوميت_بويلدير_يمبل_سيند` | `pierre_storage.commit.CommitBuilderImpl.send` | دالة |
| `بير_ستوراج_كوميت_مقطع_ملف_ساورك` | `pierre_storage.commit.chunk_file_source` | دالة |
| `بير_ستوراج_كوميت_ملف_وبيراتيون` | `pierre_storage.commit.FileOperation` | دالة |
| `بير_ستوراج_ويبهوك_بارس_بوش_يفينت` | `pierre_storage.webhook.parse_push_event` | دالة |
| `بير_ستوراج_ويبهوك_بارس_سيجناتور_هيدير` | `pierre_storage.webhook.parse_signature_header` | دالة |
| `بير_ستوراج_ويبهوك_فاليدات_ويبهوك` | `pierre_storage.webhook.validate_webhook` | دالة |
| `بير_ستوراج_ويبهوك_فاليدات_ويبهوك_سيجناتور` | `pierre_storage.webhook.validate_webhook_signature` | دالة |
| `بير_ستوراج_يرورس_ابي_خطأ` | `pierre_storage.errors.ApiError` | دالة |
| `بير_ستوراج_يرورس_ريف_حدّث_خطأ` | `pierre_storage.errors.RefUpdateError` | دالة |
| `بير_ستوراج_يرورس_ينفير_ريف_حدّث_ريسون` | `pierre_storage.errors.infer_ref_update_reason` | دالة |
| `بير_ستوراج_OP_NO_FORCE_PUSH` | `pierre_storage.OP_NO_FORCE_PUSH` | ثابت |
| `بير_ستوراج_OP_NO_PUSH` | `pierre_storage.OP_NO_PUSH` | ثابت |
| `بير_ستوراج_OP_فيريفي_SIG` | `pierre_storage.OP_VERIFY_SIG` | ثابت |
| `بير_ستوراج_أنواع_OP_NO_FORCE_PUSH` | `pierre_storage.types.OP_NO_FORCE_PUSH` | ثابت |
| `بير_ستوراج_أنواع_OP_NO_PUSH` | `pierre_storage.types.OP_NO_PUSH` | ثابت |
| `بير_ستوراج_أنواع_OP_فيريفي_SIG` | `pierre_storage.types.OP_VERIFY_SIG` | ثابت |
| `بير_ستوراج_أنواع_جيت_ملف_نمط_ريجولار` | `pierre_storage.types.GitFileMode.REGULAR` | ثابت |
| `بير_ستوراج_أنواع_جيت_ملف_نمط_سوبمودول` | `pierre_storage.types.GitFileMode.SUBMODULE` | ثابت |
| `بير_ستوراج_أنواع_جيت_ملف_نمط_سيملينك` | `pierre_storage.types.GitFileMode.SYMLINK` | ثابت |
| `بير_ستوراج_أنواع_جيت_ملف_نمط_يكسيكوتابل` | `pierre_storage.types.GitFileMode.EXECUTABLE` | ثابت |
| `بير_ستوراج_أنواع_ديف_ملف_حالة_ADDED` | `pierre_storage.types.DiffFileState.ADDED` | ثابت |
| `بير_ستوراج_أنواع_ديف_ملف_حالة_TYPE_تشانجيد` | `pierre_storage.types.DiffFileState.TYPE_CHANGED` | ثابت |
| `بير_ستوراج_أنواع_ديف_ملف_حالة_ديليتيد` | `pierre_storage.types.DiffFileState.DELETED` | ثابت |
| `بير_ستوراج_أنواع_ديف_ملف_حالة_ريناميد` | `pierre_storage.types.DiffFileState.RENAMED` | ثابت |
| `بير_ستوراج_أنواع_ديف_ملف_حالة_كوبيد` | `pierre_storage.types.DiffFileState.COPIED` | ثابت |
| `بير_ستوراج_أنواع_ديف_ملف_حالة_موديفيد` | `pierre_storage.types.DiffFileState.MODIFIED` | ثابت |
| `بير_ستوراج_أنواع_ديف_ملف_حالة_ونكنون` | `pierre_storage.types.DiffFileState.UNKNOWN` | ثابت |
| `بير_ستوراج_أنواع_ديف_ملف_حالة_ونميرجيد` | `pierre_storage.types.DiffFileState.UNMERGED` | ثابت |
| `بير_ستوراج_باكاج_فيرسيون` | `pierre_storage.PACKAGE_VERSION` | ثابت |
| `بير_ستوراج_ريبو_افتراضي_TOKEN_TTL_ثوانٍ` | `pierre_storage.repo.DEFAULT_TOKEN_TTL_SECONDS` | ثابت |
| `بير_ستوراج_فيرسيون_باكاج_NAME` | `pierre_storage.version.PACKAGE_NAME` | ثابت |
| `بير_ستوراج_فيرسيون_باكاج_فيرسيون` | `pierre_storage.version.PACKAGE_VERSION` | ثابت |
| `بير_ستوراج_كلينت_افتراضي_API_BASE_URL` | `pierre_storage.client.DEFAULT_API_BASE_URL` | ثابت |
| `بير_ستوراج_كلينت_افتراضي_API_فيرسيون` | `pierre_storage.client.DEFAULT_API_VERSION` | ثابت |
| `بير_ستوراج_كلينت_افتراضي_TOKEN_TTL_ثوانٍ` | `pierre_storage.client.DEFAULT_TOKEN_TTL_SECONDS` | ثابت |
| `بير_ستوراج_كلينت_افتراضي_ستوراج_BASE_URL` | `pierre_storage.client.DEFAULT_STORAGE_BASE_URL` | ثابت |
| `بير_ستوراج_كوميت_MAX_CHUNK_BYTES` | `pierre_storage.commit.MAX_CHUNK_BYTES` | ثابت |
| `بير_ستوراج_كوميت_افتراضي_TTL_ثوانٍ` | `pierre_storage.commit.DEFAULT_TTL_SECONDS` | ثابت |
| `بير_ستوراج_يرورس_TYPE_تشيكينج` | `pierre_storage.errors.TYPE_CHECKING` | ثابت |
