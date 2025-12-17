import logging
import sys
import time

def setup_logging():

    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.INFO)
    
    file_handler = logging.FileHandler('app.log', encoding='utf-8', mode='w')
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.WARNING)
    
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)
    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)
    
    return root_logger

def demonstrate_logging():
    logger = logging.getLogger(__name__)
    
    logger.debug("Это сообщение уровня DEBUG - для отладки")
    logger.info("Это сообщение уровня INFO - обычная информация")
    logger.warning("Это сообщение уровня WARNING - предупреждение")
    logger.error("Это сообщение уровня ERROR - ошибка")
    logger.critical("Это сообщение уровня CRITICAL - критическая ошибка")
    
    user_id = 123
    operation = "деление"
    logger.info(f"Пользователь {user_id} выполняет операцию: {operation}")
    
    start_time = time.time()
    try:
        result = 10 / 2
        logger.info(f"Результат деления: {result}")
    except ZeroDivisionError as e:
        logger.error(f"Ошибка деления на ноль: {e}", exc_info=True)
    finally:
        end_time = time.time()
        logger.debug(f"Время выполнения операции: {end_time - start_time:.4f} секунд")

if __name__ == "__main__":
    print("=== Демонстрация системы логирования ===")
    setup_logging()
    demonstrate_logging()
    print("\n✓ Логи сохранены в файл 'app.log'")
    print("✓ Сообщения уровня WARNING и выше записаны в файл")
    print("✓ Все сообщения выведены в консоль")