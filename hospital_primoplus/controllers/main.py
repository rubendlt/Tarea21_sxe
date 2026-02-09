from odoo import http

class HospitalController(http.Controller):
    @http.route('/hola', auth='public', website=True)
    def hola_mundo(self, **kw):
        return "<h1>Hola soy Rubén</h1>"