



class RequestSpec:
    @staticmethod
    def base_headers():
        return {
            "accept": "application/json",
            "Content-type": "application/json"
        }
    @staticmethod
    def auth_headers():
        ...