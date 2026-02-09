import xmlrpc.client


url = 'http://localhost:8069'
db = 'PrimoPlusSL'
username = 'rubendlt2006@gmail.com'
api_key = '6e27aaa97469673f8aa72b14f9c5c43689ec700f'

common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
uid = common.authenticate(db, username, api_key, {})

if uid:

    models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

    nuevo_id = models.execute_kw(db, uid, api_key, 'res.partner', 'create', [{
        'name': 'Cliente creado Por Python',
        'email': 'python@ejemplo.com',
        'phone': '66677788'
    }])

    print(f"Registro creado con éxito. ID asignado: {nuevo_id}")
else:
    print("Error de autenticación")