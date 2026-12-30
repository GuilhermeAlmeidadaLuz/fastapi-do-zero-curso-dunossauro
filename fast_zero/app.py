from http import HTTPStatus

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse

from fast_zero.schemas import Message, UserDB, UserList, UserPublic, UserSchema

app = FastAPI()

database = []


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {'message': 'Olá Mundo!'}


@app.get('/ola-mundo-html', response_class=HTMLResponse)
def read_ola_mundo_html():
    return """
    <html>
        <head>
            <title>Olá mundo!</title>
        </head>
        <body>
            <h1>Olá mundo!</h1>
        </body>
    </html>
    """


# User endpoints
@app.post('/users', status_code=HTTPStatus.CREATED, response_model=UserPublic)
def create_user(user: UserSchema):
    '''
    user = {
        username: str,
        email: EmailStr,
        password: str
    }

    user is a dict passed by UserSchema validation and changes to a class user.
    '''

    # print('\n\n' + f'User: {user}')  # dict representation for object
    # print(f'User Type: {type(user)}'+'\n')  # type class UserSchema - an obj

    # -> User needs an id to be saved on DB emulation
    # -> .model_dump() takes class attributes-values as dict keys-values
    # print('\n' + f'user.model_dump() result: {user.model_dump()}')

    # -> ** is a spread operator for a dict
    # print(f'**user.model_dump() result: { {**user.model_dump()} }')

    final_id = (database[-1].id) if (len(database) > 0) else 0
    # print('\n', f'Último id: {final_id}')
    # print('\n', f'Próximo id disponível: {final_id + 1}')

    # -> UserDB is a schema which inherits by UserSchema adding id as attribute
    user_with_id = UserDB(**user.model_dump(), id=final_id + 1)

    '''
    user_with_id is a object with the following attributes:
        {
            id: int,
            username: str,
            email: EmailStr,
            password: str,
        }

    A mix between UserSchema and UserDB
    '''

    database.append(user_with_id)  # user with {id,username, email, password}

    return user_with_id  # only {id, username, email} validated by UserPublic


@app.get('/users', response_model=UserList)
def read_users():
    return {'users': database}


@app.put('/users/{user_id}', response_model=UserPublic)
def update_user(user_id: int, user: UserSchema):
    # creates a list with the user found or empty list, using lenght to check 
    # user_found = [user_db for user_db in database if user_db.id == user_id]
    if user_id > len(database) or user_id < 1:
        raise HTTPException(
                status_code=HTTPStatus.NOT_FOUND, detail='User not found'
        )
    
    user_with_id = UserDB(**user.model_dump(), id=user_id)
    database[user_id - 1] = user_with_id

    return user_with_id
