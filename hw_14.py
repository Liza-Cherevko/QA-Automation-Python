import logging

# Створення та налаштування логера
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(message)s'
)

logger = logging.getLogger("log_event")



def log_event(username: str, status: str):

    logging.info(f'POST/auth, payload: login={username}')

    log_message = f"Login event - Username: {username}, Status: {status}"

    if status == "success":
        logging.info(log_message)

    elif status == "expired":
        logging.warning(f"Username: {username}, Password Status: {status}! Please update your password!")

    elif status == "failed":
        logging.error("Error: Invalid login!")


    log_message = f"Login event - Username: {username}, Status: {status}"






if __name__ == "__main__":
    log_event("Liza", "success")
    log_event("Liza", "expired")
    log_event("Liza", "failed")
