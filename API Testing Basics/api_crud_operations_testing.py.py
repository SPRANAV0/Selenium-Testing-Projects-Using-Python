
import requests
import pytest

url = "https://jsonplaceholder.typicode.com/posts"

# GET
def get_method(url):
    response = requests.get(url)
    print(response.status_code)
    print(response.json())

# POST
def post_method(url, data):
    response = requests.post(url, json=data)
    print(response.status_code)
    print(response.json())

# DELETE
def delete_method(url, id):
    response = requests.delete(url + "/" + str(id))
    print(response.status_code)


# Test GET
def test_get():
    get_method(url + "/1")


# Test POST
data = {1:{
    
    "userId": 101,
    "id": 1,
    "title": "Onepiece",
    "job": "Pirate"
},2:{
    
   "userId": 102,
    "id": 2,
    "title": "Naruto",
    "job": "Ninja"
}    
}

def test_post():
    post_method(url, data)


# Test DELETE
def test_delete():
    delete_method(url, 1)
def test_get():
    get_method(url)
