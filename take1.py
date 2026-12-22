 
TEMP_NORMAL_MIN, TEMP_NORMAL_MAX = 36.0, 37.0
TEMP_MILD_MIN, TEMP_MILD_MAX = 35.0, 38.0

PRESSURE_NORMAL_MIN, PRESSURE_NORMAL_MAX = 110, 130
PRESSURE_MILD_MIN, PRESSURE_MILD_MAX = 105, 140

PULSE_NORMAL_MIN, PULSE_NORMAL_MAX = 60, 100
PULSE_MILD_MIN, PULSE_MILD_MAX = 55, 110

try:
    temperature = float(input("Введите температуру (°C): "))
    pressure = int(input("Введите верхнее давление: "))
    pulse = int(input("Введите пульс (уд/мин): "))

    # Сначала проверяем критические отклонения, так как даже один опасный параметр требует врача
    if (
        temperature < TEMP_MILD_MIN or temperature > TEMP_MILD_MAX
        or pressure < PRESSURE_MILD_MIN or pressure > PRESSURE_MILD_MAX
        or pulse < PULSE_MILD_MIN or pulse > PULSE_MILD_MAX
    ):
        print(f"Результат (t={temperature}°C, АД={pressure}, пульс={pulse}): Требуется врач")
    elif (
        TEMP_NORMAL_MIN <= temperature <= TEMP_NORMAL_MAX
        and PRESSURE_NORMAL_MIN <= pressure <= PRESSURE_NORMAL_MAX
        and PULSE_NORMAL_MIN <= pulse <= PULSE_NORMAL_MAX
    ):
        print(f"Результат (t={temperature}°C, АД={pressure}, пульс={pulse}): Нормальное состояние")
    else:
        print(f"Результат (t={temperature}°C, АД={pressure}, пульс={pulse}): Легкое недомогание")
except ValueError:
    print("Ошибка ввода: введите корректные числовые значения.")
