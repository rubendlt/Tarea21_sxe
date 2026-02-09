import xmlrpc.client

url = 'http://localhost:8069'
db = 'PrimoPlusSL'
username = 'rubendlt2006@gmail.com'
api_key = '6e27aaa97469673f8aa72b14f9c5c43689ec700f'

try:
    common = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/common')
    uid = common.authenticate(db, username, api_key, {})

    if uid:
        print(f"Conexión exitosa. UID: {uid}")
        models = xmlrpc.client.ServerProxy(f'{url}/xmlrpc/2/object')

        clientes = models.execute_kw(db, uid, api_key, 'res.partner', 'search_read',
            [[['is_company', '=', True]]],
            {'fields': ['name', 'email'], 'limit': 5})

        print("\n---MIS CLIENTES")
        for c in clientes:

            email = c['email'] if c['email'] else "Sin email"
            print(f"Empresa: {c['name']} | Email: {email}")
    else:
        print("Error: No se pudo autenticar. Revisa la API Key.")

except Exception as e:
    print(f"Error de conexión: {e}")