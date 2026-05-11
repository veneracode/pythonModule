#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Програма для читання системної змінної з прізвищем студента
"""

import os

# Назва системної змінної
SURNAME_VAR = "SURNAME"

# Спроба прочитати значення змінної
surname = os.getenv(SURNAME_VAR)

if surname:
    print(f"Значення змінної {SURNAME_VAR}: {surname}")
else:
    print(f"Системна змінна {SURNAME_VAR} не встановлена")
