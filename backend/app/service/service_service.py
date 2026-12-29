from app.repository.service_repository import get_all_services

def list_services():
    services = get_all_services()
    return [
        {"id": service.id, "name": service.name, "price": service.price}
        for service in services
    ]