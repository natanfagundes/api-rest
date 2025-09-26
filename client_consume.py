import requests


#faz o GET, pega a requisição do site
resposta= requests.get("https://jsonplaceholder.typicode.com/posts")

#se der erro, lança execão
resposta.raise_for_status()

#converte pra json as respostas
posts= resposta.json()

primeiro= posts[0]

print(f'Tem: {primeiro} completo.')

print('userId: ',primeiro['userId'])
print('id ',primeiro['id'])
print('title: ',primeiro['title'])
print('body: ',primeiro['body'])
