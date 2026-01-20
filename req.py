import requests
import json

def token_parser(token):
    """
    Parses the token to be used in the Authorization header.
    Args:
        token (str): The token to be parsed.
    Returns:
        str: The formatted Bearer token string.
    """
    return 'Bearer {0}'.format(token)

def response_parser(method, URI, token, payload):
    """
    Parses the response from the API request.
    Args:
        method (str): The HTTP method to use (GET, POST, etc.).
        URI (str): The URI of the API endpoint.
        token (str): The token for authorization.
        payload (dict): The payload to send with the request.
    Returns:
        dict: The parsed JSON response.
    """
    headers = {
        "Accept": "application/json",
        "User-Agent": "curl/7.54"
    }
    if token:
        headers['Authorization'] = token_parser(token)

    if method == "POST":
        headers['Content-Type'] = 'application/json'

    response = requests.request(method, URI, headers=headers, data=payload)
    if response.status_code == 200:
        return json.loads(response.text)
    else:
        return {'status_code': response.status_code, 'response_message': response.text}