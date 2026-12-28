"""Deferred OpenCV loading for the target CPython 3.12 Linux image."""
import importlib
import importlib.util
import sys
from pathlib import Path


def load_opencv():
    # PyInit_cv2 requires the exact module name. It registers cv2 and its own
    # children itself. Use the same lock as Python imports, across all packs.
    from importlib._bootstrap import _ModuleLockManager
    with _ModuleLockManager("cv2"):
        if "cv2" in sys.modules or importlib.util.find_spec("cv2") is not None:
            return importlib.import_module("cv2")
        path = Path(__file__).resolve().parent / "_vendor" / "opencv" / "cv2" / "cv2.abi3.so"
        if not path.is_file():
            raise ImportError(f"OpenCV 本地库缺失，请重新解压完整节点 ZIP。预期文件 {path}")
        if any(key.startswith("cv2.") for key in tuple(sys.modules)):
            raise ImportError("检测到未完整加载的 cv2 子模块，无法安全覆盖。请重启并核对现有 OpenCV。")
        try:
            spec = importlib.util.spec_from_file_location("cv2", path)
            if spec is None or spec.loader is None:
                raise ImportError("CPython 扩展格式不受支持")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            if getattr(module, "__version__", None) != "4.13.0" or not hasattr(module, "cvtColor"):
                raise ImportError("包内 OpenCV 版本或导出函数不匹配")
        except (ImportError, OSError, RuntimeError, AttributeError) as error:
            # Initialisation started with an empty cv2 namespace. Roll back
            # only the modules created by this failed native load.
            for key in tuple(sys.modules):
                if key == "cv2" or key.startswith("cv2."):
                    sys.modules.pop(key, None)
            raise ImportError(f"无法加载随包 OpenCV 4.13.0.92。请核对 Linux x86_64、Python 3.12、NumPy 2 和系统库。详情 {error}") from error
        return module


class _CV:
    # Constants used by pre-existing default arguments, checked against the
    # pinned OpenCV wheel. They don't require a native library during import.
    INTER_NEAREST = 0
    INTER_LINEAR = 1
    INTER_CUBIC = 2
    INTER_AREA = 3

    def __getattr__(self, name):
        return getattr(load_opencv(), name)


cv2 = _CV()
