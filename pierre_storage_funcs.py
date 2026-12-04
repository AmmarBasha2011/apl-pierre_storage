"""مولّد تلقائياً — مكتبة pierre_storage لـ APL.

مكتبة pierre_storage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pierre_storage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIERRE_STORAGE_FUNCS = {
    "بير_ستوراج_أنواع_إنشاء_برانتش_نتيجة": "pierre_storage.types.CreateBranchResult",
    "بير_ستوراج_أنواع_إنشاء_تاج_نتيجة": "pierre_storage.types.CreateTagResult",
    "بير_ستوراج_أنواع_إنشاء_جيت_كريدينتيال_نتيجة": "pierre_storage.types.CreateGitCredentialResult",
    "بير_ستوراج_أنواع_إنشاء_كوميت_خيارات": "pierre_storage.types.CreateCommitOptions",
    "بير_ستوراج_أنواع_احذف_برانتش_نتيجة": "pierre_storage.types.DeleteBranchResult",
    "بير_ستوراج_أنواع_احذف_تاج_نتيجة": "pierre_storage.types.DeleteTagResult",
    "بير_ستوراج_أنواع_احذف_ريبو_نتيجة": "pierre_storage.types.DeleteRepoResult",
    "بير_ستوراج_أنواع_بارسيد_ويبهوك_سيجناتور": "pierre_storage.types.ParsedWebhookSignature",
    "بير_ستوراج_أنواع_برانتش_معلومات": "pierre_storage.types.BranchInfo",
    "بير_ستوراج_أنواع_بريفيو_ميرج_بلوب": "pierre_storage.types.PreviewMergeBlob",
    "بير_ستوراج_أنواع_بريفيو_ميرج_فيلتيريد_كونفليكت": "pierre_storage.types.PreviewMergeFilteredConflict",
    "بير_ستوراج_أنواع_بريفيو_ميرج_كونفليكت": "pierre_storage.types.PreviewMergeConflict",
    "بير_ستوراج_أنواع_بريفيو_ميرج_نتيجة": "pierre_storage.types.PreviewMergeResult",
    "بير_ستوراج_أنواع_بلام_سطر": "pierre_storage.types.BlameLine",
    "بير_ستوراج_أنواع_بلام_نتيجة": "pierre_storage.types.BlameResult",
    "بير_ستوراج_أنواع_بوبليك_جيت_هوب_أساس_ريبو_اوث": "pierre_storage.types.PublicGitHubBaseRepoAuth",
    "بير_ستوراج_أنواع_تاج_معلومات": "pierre_storage.types.TagInfo",
    "بير_ستوراج_أنواع_تري_ينتري": "pierre_storage.types.TreeEntry",
    "بير_ستوراج_أنواع_جريب_ريبو_معلومات": "pierre_storage.types.GrepRepoInfo",
    "بير_ستوراج_أنواع_جريب_سطر": "pierre_storage.types.GrepLine",
    "بير_ستوراج_أنواع_جريب_كويري_نتيجة": "pierre_storage.types.GrepQueryResult",
    "بير_ستوراج_أنواع_جريب_ملف_طابق": "pierre_storage.types.GrepFileMatch",
    "بير_ستوراج_أنواع_جريب_نتيجة": "pierre_storage.types.GrepResult",
    "بير_ستوراج_أنواع_جلب_برانتش_ديف_نتيجة": "pierre_storage.types.GetBranchDiffResult",
    "بير_ستوراج_أنواع_جلب_كوميت_ديف_نتيجة": "pierre_storage.types.GetCommitDiffResult",
    "بير_ستوراج_أنواع_جلب_كوميت_نتيجة": "pierre_storage.types.GetCommitResult",
    "بير_ستوراج_أنواع_جيت_ستوراج_خيارات": "pierre_storage.types.GitStorageOptions",
    "بير_ستوراج_أنواع_جيت_كريدينتيال": "pierre_storage.types.GitCredential",
    "بير_ستوراج_أنواع_جيت_ملف_نمط": "pierre_storage.types.GitFileMode",
    "بير_ستوراج_أنواع_جيت_هوب_أساس_ريبو": "pierre_storage.types.GitHubBaseRepo",
    "بير_ستوراج_أنواع_جينيريك_جيت_أساس_ريبو": "pierre_storage.types.GenericGitBaseRepo",
    "بير_ستوراج_أنواع_ديف_إحصاءات": "pierre_storage.types.DiffStats",
    "بير_ستوراج_أنواع_ديف_ملف_حالة": "pierre_storage.types.DiffFileState",
    "بير_ستوراج_أنواع_ريبو": "pierre_storage.types.Repo",
    "بير_ستوراج_أنواع_ريبو_أساس_معلومات": "pierre_storage.types.RepoBaseInfo",
    "بير_ستوراج_أنواع_ريبو_ألحق_نوت": "pierre_storage.types.Repo.append_note",
    "بير_ستوراج_أنواع_ريبو_إنشاء_برانتش": "pierre_storage.types.Repo.create_branch",
    "بير_ستوراج_أنواع_ريبو_إنشاء_تاج": "pierre_storage.types.Repo.create_tag",
    "بير_ستوراج_أنواع_ريبو_إنشاء_كوميت": "pierre_storage.types.Repo.create_commit",
    "بير_ستوراج_أنواع_ريبو_إنشاء_كوميت_فروم_ديف": "pierre_storage.types.Repo.create_commit_from_diff",
    "بير_ستوراج_أنواع_ريبو_إنشاء_نوت": "pierre_storage.types.Repo.create_note",
    "بير_ستوراج_أنواع_ريبو_احذف_برانتش": "pierre_storage.types.Repo.delete_branch",
    "بير_ستوراج_أنواع_ريبو_احذف_تاج": "pierre_storage.types.Repo.delete_tag",
    "بير_ستوراج_أنواع_ريبو_احذف_نوت": "pierre_storage.types.Repo.delete_note",
    "بير_ستوراج_أنواع_ريبو_بروموت_يفيميرال_برانتش": "pierre_storage.types.Repo.promote_ephemeral_branch",
    "بير_ستوراج_أنواع_ريبو_بريفيو_ميرج": "pierre_storage.types.Repo.preview_merge",
    "بير_ستوراج_أنواع_ريبو_بول_وبستريم": "pierre_storage.types.Repo.pull_upstream",
    "بير_ستوراج_أنواع_ريبو_جريب": "pierre_storage.types.Repo.grep",
    "بير_ستوراج_أنواع_ريبو_جلب_ارتشيف_تدفق": "pierre_storage.types.Repo.get_archive_stream",
    "بير_ستوراج_أنواع_ريبو_جلب_برانتش_ديف": "pierre_storage.types.Repo.get_branch_diff",
    "بير_ستوراج_أنواع_ريبو_جلب_بلام": "pierre_storage.types.Repo.get_blame",
    "بير_ستوراج_أنواع_ريبو_جلب_ريموت_ورل": "pierre_storage.types.Repo.get_remote_url",
    "بير_ستوراج_أنواع_ريبو_جلب_كوميت": "pierre_storage.types.Repo.get_commit",
    "بير_ستوراج_أنواع_ريبو_جلب_كوميت_ديف": "pierre_storage.types.Repo.get_commit_diff",
    "بير_ستوراج_أنواع_ريبو_جلب_ملف_تدفق": "pierre_storage.types.Repo.get_file_stream",
    "بير_ستوراج_أنواع_ريبو_جلب_نوت": "pierre_storage.types.Repo.get_note",
    "بير_ستوراج_أنواع_ريبو_جلب_يفيميرال_ريموت_ورل": "pierre_storage.types.Repo.get_ephemeral_remote_url",
    "بير_ستوراج_أنواع_ريبو_جلب_يمبورت_ريموت_ورل": "pierre_storage.types.Repo.get_import_remote_url",
    "بير_ستوراج_أنواع_ريبو_رأس_ملف": "pierre_storage.types.Repo.head_file",
    "بير_ستوراج_أنواع_ريبو_ريستور_كوميت": "pierre_storage.types.Repo.restore_commit",
    "بير_ستوراج_أنواع_ريبو_قائمة_برانتشيس": "pierre_storage.types.Repo.list_branches",
    "بير_ستوراج_أنواع_ريبو_قائمة_تاجس": "pierre_storage.types.Repo.list_tags",
    "بير_ستوراج_أنواع_ريبو_قائمة_فيليس": "pierre_storage.types.Repo.list_files",
    "بير_ستوراج_أنواع_ريبو_قائمة_فيليس_ويث_ميتاداتا": "pierre_storage.types.Repo.list_files_with_metadata",
    "بير_ستوراج_أنواع_ريبو_قائمة_كوميتس": "pierre_storage.types.Repo.list_commits",
    "بير_ستوراج_أنواع_ريبو_قائمة_نوتيس_ريفس": "pierre_storage.types.Repo.list_notes_refs",
    "بير_ستوراج_أنواع_ريبو_معلومات": "pierre_storage.types.RepoInfo",
    "بير_ستوراج_أنواع_ريبو_ميرج": "pierre_storage.types.Repo.merge",
    "بير_ستوراج_أنواع_ريستور_كوميت_نتيجة": "pierre_storage.types.RestoreCommitResult",
    "بير_ستوراج_أنواع_ريف_بوليسي": "pierre_storage.types.RefPolicy",
    "بير_ستوراج_أنواع_ريف_حدّث": "pierre_storage.types.RefUpdate",
    "بير_ستوراج_أنواع_فورك_أساس_ريبو": "pierre_storage.types.ForkBaseRepo",
    "بير_ستوراج_أنواع_فيلتيريد_ملف": "pierre_storage.types.FilteredFile",
    "بير_ستوراج_أنواع_قائمة_برانتشيس_نتيجة": "pierre_storage.types.ListBranchesResult",
    "بير_ستوراج_أنواع_قائمة_تاجس_نتيجة": "pierre_storage.types.ListTagsResult",
    "بير_ستوراج_أنواع_قائمة_ريبوس_نتيجة": "pierre_storage.types.ListReposResult",
    "بير_ستوراج_أنواع_قائمة_فيليس_نتيجة": "pierre_storage.types.ListFilesResult",
    "بير_ستوراج_أنواع_قائمة_فيليس_ويث_ميتاداتا_نتيجة": "pierre_storage.types.ListFilesWithMetadataResult",
    "بير_ستوراج_أنواع_قائمة_كوميتس_نتيجة": "pierre_storage.types.ListCommitsResult",
    "بير_ستوراج_أنواع_قائمة_نوتيس_ريفس_نتيجة": "pierre_storage.types.ListNotesRefsResult",
    "بير_ستوراج_أنواع_كوميت_بويلدير": "pierre_storage.types.CommitBuilder",
    "بير_ستوراج_أنواع_كوميت_بويلدير_أضف_ملف": "pierre_storage.types.CommitBuilder.add_file",
    "بير_ستوراج_أنواع_كوميت_بويلدير_أضف_ملف_فروم_نص": "pierre_storage.types.CommitBuilder.add_file_from_string",
    "بير_ستوراج_أنواع_كوميت_بويلدير_احذف_مسار": "pierre_storage.types.CommitBuilder.delete_path",
    "بير_ستوراج_أنواع_كوميت_بويلدير_سيند": "pierre_storage.types.CommitBuilder.send",
    "بير_ستوراج_أنواع_كوميت_سيجناتور": "pierre_storage.types.CommitSignature",
    "بير_ستوراج_أنواع_كوميت_معلومات": "pierre_storage.types.CommitInfo",
    "بير_ستوراج_أنواع_كوميت_ميتاداتا": "pierre_storage.types.CommitMetadata",
    "بير_ستوراج_أنواع_كوميت_نتيجة": "pierre_storage.types.CommitResult",
    "بير_ستوراج_أنواع_ملف_ديف": "pierre_storage.types.FileDiff",
    "بير_ستوراج_أنواع_ملف_ريكويست_هيديرس": "pierre_storage.types.FileRequestHeaders",
    "بير_ستوراج_أنواع_ملف_ميتاداتا": "pierre_storage.types.FileMetadata",
    "بير_ستوراج_أنواع_ملف_ويث_ميتاداتا": "pierre_storage.types.FileWithMetadata",
    "بير_ستوراج_أنواع_ميرج_برانتشيس_خيارات": "pierre_storage.types.MergeBranchesOptions",
    "بير_ستوراج_أنواع_ميرج_برانتشيس_نتيجة": "pierre_storage.types.MergeBranchesResult",
    "بير_ستوراج_أنواع_ميرج_تارجيت_نتيجة": "pierre_storage.types.MergeTargetResult",
    "بير_ستوراج_أنواع_ميرج_ساورك_نتيجة": "pierre_storage.types.MergeSourceResult",
    "بير_ستوراج_أنواع_نوت_اقرأ_نتيجة": "pierre_storage.types.NoteReadResult",
    "بير_ستوراج_أنواع_نوت_اكتب_نتيجة": "pierre_storage.types.NoteWriteResult",
    "بير_ستوراج_أنواع_نوت_اكتب_نتيجة_بيلود": "pierre_storage.types.NoteWriteResultPayload",
    "بير_ستوراج_أنواع_نوتيس_ريف_معلومات": "pierre_storage.types.NotesRefInfo",
    "بير_ستوراج_أنواع_ويبهوك_بوش_يفينت": "pierre_storage.types.WebhookPushEvent",
    "بير_ستوراج_أنواع_ويبهوك_فاليداتيون_خيارات": "pierre_storage.types.WebhookValidationOptions",
    "بير_ستوراج_أنواع_ويبهوك_فاليداتيون_نتيجة": "pierre_storage.types.WebhookValidationResult",
    "بير_ستوراج_أنواع_ويبهوك_ونكنون_يفينت": "pierre_storage.types.WebhookUnknownEvent",
    "بير_ستوراج_اوث_جينيرات_جوت": "pierre_storage.auth.generate_jwt",
    "بير_ستوراج_اوث_ينكود_ريفس_كليم": "pierre_storage.auth.encode_refs_claim",
    "بير_ستوراج_ريبو_بارس_ملف_ميتاداتا_هيديرس": "pierre_storage.repo.parse_file_metadata_headers",
    "بير_ستوراج_ريبو_بويلد_كونديتيونال_هيديرس": "pierre_storage.repo.build_conditional_headers",
    "بير_ستوراج_ريبو_ريبو_يمبل": "pierre_storage.repo.RepoImpl",
    "بير_ستوراج_ريبو_ريبو_يمبل_ألحق_نوت": "pierre_storage.repo.RepoImpl.append_note",
    "بير_ستوراج_ريبو_ريبو_يمبل_إنشاء_برانتش": "pierre_storage.repo.RepoImpl.create_branch",
    "بير_ستوراج_ريبو_ريبو_يمبل_إنشاء_تاج": "pierre_storage.repo.RepoImpl.create_tag",
    "بير_ستوراج_ريبو_ريبو_يمبل_إنشاء_كوميت": "pierre_storage.repo.RepoImpl.create_commit",
    "بير_ستوراج_ريبو_ريبو_يمبل_إنشاء_كوميت_فروم_ديف": "pierre_storage.repo.RepoImpl.create_commit_from_diff",
    "بير_ستوراج_ريبو_ريبو_يمبل_إنشاء_نوت": "pierre_storage.repo.RepoImpl.create_note",
    "بير_ستوراج_ريبو_ريبو_يمبل_احذف_برانتش": "pierre_storage.repo.RepoImpl.delete_branch",
    "بير_ستوراج_ريبو_ريبو_يمبل_احذف_تاج": "pierre_storage.repo.RepoImpl.delete_tag",
    "بير_ستوراج_ريبو_ريبو_يمبل_احذف_نوت": "pierre_storage.repo.RepoImpl.delete_note",
    "بير_ستوراج_ريبو_ريبو_يمبل_بروموت_يفيميرال_برانتش": "pierre_storage.repo.RepoImpl.promote_ephemeral_branch",
    "بير_ستوراج_ريبو_ريبو_يمبل_بريفيو_ميرج": "pierre_storage.repo.RepoImpl.preview_merge",
    "بير_ستوراج_ريبو_ريبو_يمبل_بول_وبستريم": "pierre_storage.repo.RepoImpl.pull_upstream",
    "بير_ستوراج_ريبو_ريبو_يمبل_جريب": "pierre_storage.repo.RepoImpl.grep",
    "بير_ستوراج_ريبو_ريبو_يمبل_جلب_ارتشيف_تدفق": "pierre_storage.repo.RepoImpl.get_archive_stream",
    "بير_ستوراج_ريبو_ريبو_يمبل_جلب_برانتش_ديف": "pierre_storage.repo.RepoImpl.get_branch_diff",
    "بير_ستوراج_ريبو_ريبو_يمبل_جلب_بلام": "pierre_storage.repo.RepoImpl.get_blame",
    "بير_ستوراج_ريبو_ريبو_يمبل_جلب_ريموت_ورل": "pierre_storage.repo.RepoImpl.get_remote_url",
    "بير_ستوراج_ريبو_ريبو_يمبل_جلب_كوميت": "pierre_storage.repo.RepoImpl.get_commit",
    "بير_ستوراج_ريبو_ريبو_يمبل_جلب_كوميت_ديف": "pierre_storage.repo.RepoImpl.get_commit_diff",
    "بير_ستوراج_ريبو_ريبو_يمبل_جلب_ملف_تدفق": "pierre_storage.repo.RepoImpl.get_file_stream",
    "بير_ستوراج_ريبو_ريبو_يمبل_جلب_نوت": "pierre_storage.repo.RepoImpl.get_note",
    "بير_ستوراج_ريبو_ريبو_يمبل_جلب_يفيميرال_ريموت_ورل": "pierre_storage.repo.RepoImpl.get_ephemeral_remote_url",
    "بير_ستوراج_ريبو_ريبو_يمبل_جلب_يمبورت_ريموت_ورل": "pierre_storage.repo.RepoImpl.get_import_remote_url",
    "بير_ستوراج_ريبو_ريبو_يمبل_رأس_ملف": "pierre_storage.repo.RepoImpl.head_file",
    "بير_ستوراج_ريبو_ريبو_يمبل_ريستور_كوميت": "pierre_storage.repo.RepoImpl.restore_commit",
    "بير_ستوراج_ريبو_ريبو_يمبل_قائمة_برانتشيس": "pierre_storage.repo.RepoImpl.list_branches",
    "بير_ستوراج_ريبو_ريبو_يمبل_قائمة_تاجس": "pierre_storage.repo.RepoImpl.list_tags",
    "بير_ستوراج_ريبو_ريبو_يمبل_قائمة_فيليس": "pierre_storage.repo.RepoImpl.list_files",
    "بير_ستوراج_ريبو_ريبو_يمبل_قائمة_فيليس_ويث_ميتاداتا": "pierre_storage.repo.RepoImpl.list_files_with_metadata",
    "بير_ستوراج_ريبو_ريبو_يمبل_قائمة_كوميتس": "pierre_storage.repo.RepoImpl.list_commits",
    "بير_ستوراج_ريبو_ريبو_يمبل_قائمة_نوتيس_ريفس": "pierre_storage.repo.RepoImpl.list_notes_refs",
    "بير_ستوراج_ريبو_ريبو_يمبل_ميرج": "pierre_storage.repo.RepoImpl.merge",
    "بير_ستوراج_ريبو_ريسولف_ينفوكاتيون_مدة_حياة_ثوانٍ": "pierre_storage.repo.resolve_invocation_ttl_seconds",
    "بير_ستوراج_ريبو_ستريمينج_ريسبونس": "pierre_storage.repo.StreamingResponse",
    "بير_ستوراج_ريبو_ستريمينج_ريسبونس_اكلوس": "pierre_storage.repo.StreamingResponse.aclose",
    "بير_ستوراج_ريبو_نورماليز_ديف_حالة": "pierre_storage.repo.normalize_diff_state",
    "بير_ستوراج_ريبو_نورماليز_وبتيونال_ريف": "pierre_storage.repo.normalize_optional_ref",
    "بير_ستوراج_ريبو_نورماليز_وبتيونال_سيجناتور": "pierre_storage.repo.normalize_optional_signature",
    "بير_ستوراج_ريبو_نورماليز_وبتيونال_نص": "pierre_storage.repo.normalize_optional_string",
    "بير_ستوراج_فيرسيون_جلب_وسير_اجينت": "pierre_storage.version.get_user_agent",
    "بير_ستوراج_كلينت_إنشاء_كلينت": "pierre_storage.client.create_client",
    "بير_ستوراج_كلينت_جيت_ستوراج": "pierre_storage.client.GitStorage",
    "بير_ستوراج_كلينت_جيت_ستوراج_إنشاء_جيت_كريدينتيال": "pierre_storage.client.GitStorage.create_git_credential",
    "بير_ستوراج_كلينت_جيت_ستوراج_إنشاء_ريبو": "pierre_storage.client.GitStorage.create_repo",
    "بير_ستوراج_كلينت_جيت_ستوراج_احذف_جيت_كريدينتيال": "pierre_storage.client.GitStorage.delete_git_credential",
    "بير_ستوراج_كلينت_جيت_ستوراج_احذف_ريبو": "pierre_storage.client.GitStorage.delete_repo",
    "بير_ستوراج_كلينت_جيت_ستوراج_جد_واحد": "pierre_storage.client.GitStorage.find_one",
    "بير_ستوراج_كلينت_جيت_ستوراج_جلب_إعداد": "pierre_storage.client.GitStorage.get_config",
    "بير_ستوراج_كلينت_جيت_ستوراج_جلب_افتراضي_ابي_أساس_ورل": "pierre_storage.client.GitStorage.get_default_api_base_url",
    "بير_ستوراج_كلينت_جيت_ستوراج_جلب_افتراضي_ستوراج_أساس_ورل": "pierre_storage.client.GitStorage.get_default_storage_base_url",
    "بير_ستوراج_كلينت_جيت_ستوراج_حدّث_جيت_كريدينتيال": "pierre_storage.client.GitStorage.update_git_credential",
    "بير_ستوراج_كلينت_جيت_ستوراج_ريبو": "pierre_storage.client.GitStorage.repo",
    "بير_ستوراج_كلينت_جيت_ستوراج_قائمة_ريبوس": "pierre_storage.client.GitStorage.list_repos",
    "بير_ستوراج_كوميت_ريسولف_كوميت_مدة_حياة_ثوانٍ": "pierre_storage.commit.resolve_commit_ttl_seconds",
    "بير_ستوراج_كوميت_سيند_ديف_كوميت_ريكويست": "pierre_storage.commit.send_diff_commit_request",
    "بير_ستوراج_كوميت_كوميت_بويلدير_يمبل": "pierre_storage.commit.CommitBuilderImpl",
    "بير_ستوراج_كوميت_كوميت_بويلدير_يمبل_أضف_ملف": "pierre_storage.commit.CommitBuilderImpl.add_file",
    "بير_ستوراج_كوميت_كوميت_بويلدير_يمبل_أضف_ملف_فروم_نص": "pierre_storage.commit.CommitBuilderImpl.add_file_from_string",
    "بير_ستوراج_كوميت_كوميت_بويلدير_يمبل_احذف_مسار": "pierre_storage.commit.CommitBuilderImpl.delete_path",
    "بير_ستوراج_كوميت_كوميت_بويلدير_يمبل_سيند": "pierre_storage.commit.CommitBuilderImpl.send",
    "بير_ستوراج_كوميت_مقطع_ملف_ساورك": "pierre_storage.commit.chunk_file_source",
    "بير_ستوراج_كوميت_ملف_وبيراتيون": "pierre_storage.commit.FileOperation",
    "بير_ستوراج_ويبهوك_بارس_بوش_يفينت": "pierre_storage.webhook.parse_push_event",
    "بير_ستوراج_ويبهوك_بارس_سيجناتور_هيدير": "pierre_storage.webhook.parse_signature_header",
    "بير_ستوراج_ويبهوك_فاليدات_ويبهوك": "pierre_storage.webhook.validate_webhook",
    "بير_ستوراج_ويبهوك_فاليدات_ويبهوك_سيجناتور": "pierre_storage.webhook.validate_webhook_signature",
    "بير_ستوراج_يرورس_ابي_خطأ": "pierre_storage.errors.ApiError",
    "بير_ستوراج_يرورس_ريف_حدّث_خطأ": "pierre_storage.errors.RefUpdateError",
    "بير_ستوراج_يرورس_ينفير_ريف_حدّث_ريسون": "pierre_storage.errors.infer_ref_update_reason",
}

PIERRE_STORAGE_CONSTS = {
    "بير_ستوراج_OP_NO_FORCE_PUSH": "pierre_storage.OP_NO_FORCE_PUSH",
    "بير_ستوراج_OP_NO_PUSH": "pierre_storage.OP_NO_PUSH",
    "بير_ستوراج_OP_فيريفي_SIG": "pierre_storage.OP_VERIFY_SIG",
    "بير_ستوراج_أنواع_OP_NO_FORCE_PUSH": "pierre_storage.types.OP_NO_FORCE_PUSH",
    "بير_ستوراج_أنواع_OP_NO_PUSH": "pierre_storage.types.OP_NO_PUSH",
    "بير_ستوراج_أنواع_OP_فيريفي_SIG": "pierre_storage.types.OP_VERIFY_SIG",
    "بير_ستوراج_أنواع_جيت_ملف_نمط_ريجولار": "pierre_storage.types.GitFileMode.REGULAR",
    "بير_ستوراج_أنواع_جيت_ملف_نمط_سوبمودول": "pierre_storage.types.GitFileMode.SUBMODULE",
    "بير_ستوراج_أنواع_جيت_ملف_نمط_سيملينك": "pierre_storage.types.GitFileMode.SYMLINK",
    "بير_ستوراج_أنواع_جيت_ملف_نمط_يكسيكوتابل": "pierre_storage.types.GitFileMode.EXECUTABLE",
    "بير_ستوراج_أنواع_ديف_ملف_حالة_ADDED": "pierre_storage.types.DiffFileState.ADDED",
    "بير_ستوراج_أنواع_ديف_ملف_حالة_TYPE_تشانجيد": "pierre_storage.types.DiffFileState.TYPE_CHANGED",
    "بير_ستوراج_أنواع_ديف_ملف_حالة_ديليتيد": "pierre_storage.types.DiffFileState.DELETED",
    "بير_ستوراج_أنواع_ديف_ملف_حالة_ريناميد": "pierre_storage.types.DiffFileState.RENAMED",
    "بير_ستوراج_أنواع_ديف_ملف_حالة_كوبيد": "pierre_storage.types.DiffFileState.COPIED",
    "بير_ستوراج_أنواع_ديف_ملف_حالة_موديفيد": "pierre_storage.types.DiffFileState.MODIFIED",
    "بير_ستوراج_أنواع_ديف_ملف_حالة_ونكنون": "pierre_storage.types.DiffFileState.UNKNOWN",
    "بير_ستوراج_أنواع_ديف_ملف_حالة_ونميرجيد": "pierre_storage.types.DiffFileState.UNMERGED",
    "بير_ستوراج_باكاج_فيرسيون": "pierre_storage.PACKAGE_VERSION",
    "بير_ستوراج_ريبو_افتراضي_TOKEN_TTL_ثوانٍ": "pierre_storage.repo.DEFAULT_TOKEN_TTL_SECONDS",
    "بير_ستوراج_فيرسيون_باكاج_NAME": "pierre_storage.version.PACKAGE_NAME",
    "بير_ستوراج_فيرسيون_باكاج_فيرسيون": "pierre_storage.version.PACKAGE_VERSION",
    "بير_ستوراج_كلينت_افتراضي_API_BASE_URL": "pierre_storage.client.DEFAULT_API_BASE_URL",
    "بير_ستوراج_كلينت_افتراضي_API_فيرسيون": "pierre_storage.client.DEFAULT_API_VERSION",
    "بير_ستوراج_كلينت_افتراضي_TOKEN_TTL_ثوانٍ": "pierre_storage.client.DEFAULT_TOKEN_TTL_SECONDS",
    "بير_ستوراج_كلينت_افتراضي_ستوراج_BASE_URL": "pierre_storage.client.DEFAULT_STORAGE_BASE_URL",
    "بير_ستوراج_كوميت_MAX_CHUNK_BYTES": "pierre_storage.commit.MAX_CHUNK_BYTES",
    "بير_ستوراج_كوميت_افتراضي_TTL_ثوانٍ": "pierre_storage.commit.DEFAULT_TTL_SECONDS",
    "بير_ستوراج_يرورس_TYPE_تشيكينج": "pierre_storage.errors.TYPE_CHECKING",
}

IMPORT_MODULES = ['pierre_storage', 'pierre_storage.auth', 'pierre_storage.client', 'pierre_storage.commit', 'pierre_storage.errors', 'pierre_storage.repo', 'pierre_storage.types', 'pierre_storage.version', 'pierre_storage.webhook']
IMPORT_CHECK = r"(?<![\w.])(?:pierre_storage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIERRE_STORAGE_HELP = [
    "# pierre_storage - مكتبة pierre_storage للغة APL",
]

_PIERRE_STORAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pierre_storage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIERRE_STORAGE_CONSTS:
        return PIERRE_STORAGE_CONSTS[word]
    if word in PIERRE_STORAGE_FUNCS:
        return PIERRE_STORAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIERRE_STORAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIERRE_STORAGE_TOKEN.sub(_pierre_storage_replace, text)
