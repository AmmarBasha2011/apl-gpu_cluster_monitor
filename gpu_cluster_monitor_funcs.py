"""مولّد تلقائياً — مكتبة gpu_cluster_monitor لـ APL.

مكتبة gpu_cluster_monitor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gpu_cluster_monitor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GPU_CLUSTER_MONITOR_FUNCS = {
    "مكتبة_مين_أضف_كلوستير_ينتيراكتيف": "gpu_cluster_monitor.main.add_cluster_interactive",
    "مكتبة_مين_إنشاء_افتراضي_سيتينجس_ملف": "gpu_cluster_monitor.main.create_default_settings_file",
    "مكتبة_مين_احذف_كلوستير_ينتيراكتيف": "gpu_cluster_monitor.main.remove_cluster_interactive",
    "مكتبة_مين_جلب_جبو_معلومات_سوبروسيس": "gpu_cluster_monitor.main.get_gpu_info_subprocess",
    "مكتبة_مين_جينيرات_بروبليم_جبوس_تابل": "gpu_cluster_monitor.main.generate_problem_gpus_table",
    "مكتبة_مين_جينيرات_ديتيليد_جبو_تابل": "gpu_cluster_monitor.main.generate_detailed_gpu_table",
    "مكتبة_مين_جينيرات_هوست_سوماري_تابل": "gpu_cluster_monitor.main.generate_host_summary_table",
    "مكتبة_مين_حمّل_جلوبال_سيتينجس": "gpu_cluster_monitor.main.load_global_settings",
    "مكتبة_مين_حمّل_كلوستير_إعداد": "gpu_cluster_monitor.main.load_cluster_config",
    "مكتبة_مين_سيتوب_ارج_بارسير": "gpu_cluster_monitor.main.setup_arg_parser",
    "مكتبة_مين_قائمة_كلوستير_كونفيجس": "gpu_cluster_monitor.main.list_cluster_configs",
    "مكتبة_مين_مين": "gpu_cluster_monitor.main.main",
    "مكتبة_مين_يكسيكوت_سيتينجس_ينيت_كوماند": "gpu_cluster_monitor.main.execute_settings_init_command",
    "مكتبة_مين_يكسيكوت_مونيتور_كوماند": "gpu_cluster_monitor.main.execute_monitor_command",
    "مكتبة_مين_ينسور_إعداد_دير_يكسيستس": "gpu_cluster_monitor.main.ensure_config_dir_exists",
}

GPU_CLUSTER_MONITOR_CONSTS = {
    "مكتبة_مين_BUSY_GPU_EMOJI": "gpu_cluster_monitor.main.BUSY_GPU_EMOJI",
    "مكتبة_مين_IDLE_GPU_EMOJI": "gpu_cluster_monitor.main.IDLE_GPU_EMOJI",
    "مكتبة_مين_SSH_مهلة": "gpu_cluster_monitor.main.SSH_TIMEOUT",
    "مكتبة_مين_TEMP_CRIT_ثريشولد": "gpu_cluster_monitor.main.TEMP_CRIT_THRESHOLD",
    "مكتبة_مين_TEMP_WARN_ثريشولد": "gpu_cluster_monitor.main.TEMP_WARN_THRESHOLD",
    "مكتبة_مين_افتراضي_كلوستير_إعداد_DIR": "gpu_cluster_monitor.main.DEFAULT_CLUSTER_CONFIG_DIR",
    "مكتبة_مين_جلوبال_سيتينجس_فيلينام": "gpu_cluster_monitor.main.GLOBAL_SETTINGS_FILENAME",
    "مكتبة_مين_ستاتوس_EMOJI_ERROR": "gpu_cluster_monitor.main.STATUS_EMOJI_ERROR",
    "مكتبة_مين_ستاتوس_EMOJI_OK": "gpu_cluster_monitor.main.STATUS_EMOJI_OK",
    "مكتبة_مين_ستاتوس_EMOJI_WARN": "gpu_cluster_monitor.main.STATUS_EMOJI_WARN",
    "مكتبة_مين_ستاتوس_EMOJI_ونريتشابل": "gpu_cluster_monitor.main.STATUS_EMOJI_UNREACHABLE",
    "مكتبة_مين_نفيديا_SMI_مهلة": "gpu_cluster_monitor.main.NVIDIA_SMI_TIMEOUT",
}

IMPORT_MODULES = ['gpu_cluster_monitor', 'gpu_cluster_monitor.main']
IMPORT_CHECK = r"(?<![\w.])(?:gpu_cluster_monitor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GPU_CLUSTER_MONITOR_HELP = [
    "# gpu_cluster_monitor - مكتبة gpu_cluster_monitor للغة APL",
]

_GPU_CLUSTER_MONITOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gpu_cluster_monitor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GPU_CLUSTER_MONITOR_CONSTS:
        return GPU_CLUSTER_MONITOR_CONSTS[word]
    if word in GPU_CLUSTER_MONITOR_FUNCS:
        return GPU_CLUSTER_MONITOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GPU_CLUSTER_MONITOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GPU_CLUSTER_MONITOR_TOKEN.sub(_gpu_cluster_monitor_replace, text)
