import requests


class ApiManager:
    def post(
        self,
        url,
        header,
        body,
    ):
        response = requests.post(url, headers=header, json=body)

        return response.json()
