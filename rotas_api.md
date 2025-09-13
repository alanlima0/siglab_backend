##### Rotas de **Laboratórios**

GET     /laboratorios/                 -> lista todos
POST    /laboratorios/                 -> cria
GET     /laboratorios/{id}/            -> detalhe
PUT     /laboratorios/{id}/            -> atualiza (substitui)PATCH   /laboratorios/{id}/            -> atualiza parcialmente
DELETE  /laboratorios/{id}/            -> remove

##### Rotas de **Horários de Funcionamento**

GET     /horarios-funcionamento/       -> lista todos
POST    /horarios-funcionamento/       -> cria
GET     /horarios-funcionamento/{id}/  -> detalhe
PUT     /horarios-funcionamento/{id}/  -> atualiza
PATCH   /horarios-funcionamento/{id}/  -> atualiza parcialmente
DELETE  /horarios-funcionamento/{id}/  -> remove

##### Rotas de **Horários Fixos**

GET     /horarios-fixos/                       -> lista todos
POST    /horarios-fixos/                       -> cria
GET     /horarios-fixos/{id}/                  -> detalhe
PUT     /horarios-fixos/{id}/                  -> atualiza
PATCH   /horarios-fixos/{id}/                  -> atualiza parcialmente
DELETE  /horarios-fixos/{id}/                  -> remove

GET     /horarios-fixos/por-laboratorio/{id}/  -> busca horários fixos por laboratório (rota do @action)
GET     /horarios-fixos/laboratorio/{id}/      -> busca horários fixos por laboratório (rota manual no urls.py)

##### Rotas de **Reservas**

GET     /reservas/                       -> lista todos
POST    /reservas/                       -> cria
GET     /reservas/{id}/                  -> detalhe
PUT     /reservas/{id}/                  -> atualiza
PATCH   /reservas/{id}/                  -> atualiza parcialmente
DELETE  /reservas/{id}/                  -> remove

GET     /reservas/por-laboratorio/{id}/  -> busca reservas por laboratório (rota do @action)
GET     /reservas/professor/{id}/        -> busca reservas por professor (rota manual no urls.py)

##### Rotas de **Cadastro/Login**

POST    /professor/cadastro/             -> solicitar cadastro de professor

GET     /professor/lista/                -> listar professores
POST    /coordenador/cadastro/           -> solicitar cadastro de coordenador
GET     /coordenador/lista/              -> listar coordenadores
POST    /login/                          -> login (provavelmente retorna token/session)
