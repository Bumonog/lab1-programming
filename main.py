from log_utils import *
import log_utils

log_utils._log_info("Программа запущена")

name = safe_str("Введите имя: ", min_len=2, max_len=30)

age = safe_int(
        "Введите возраст: ",
        min_value=1,
        max_value=120
    )

salary = safe_float(
        "Введите зарплату: ",
        min_value=0,
        default=1000.0
    )

    
log_utils._log_info("Программа завершена")