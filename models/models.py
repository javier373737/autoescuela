from datetime import date
from odoo import models, fields

class Autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _description = 'Autoescuela'

    name = fields.Char(string='Nomre', required=True)
    domilio = fields.Char(string='Domicilio')
    localidad = fields.Char(string='Localidad')
    provincia = fields.Char(string='Provincia')
    contacto = fields.Char(string='Contacto')

    examen_ids = fields.Many2many(
        comodel_name='autoescuela.examen',
        string='Exámenes'
    )
    profesor_ids = fields.One2many(
        comodel_name='autoescuela.profesor',
        inverse_name='autoescuela_id',
        string='Profesores'
    )
    alumno_ids = fields.One2many(
        comodel_name='autoescuela.alumno',
        inverse_name='autoescuela_id',
        string='Alumnos'
    )

class Profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'Profesor de Autoescuela'

    name = fields.Char(string='Nombre', required=True)
    dni = fields.Char(string='DNI', required=True)
    coche = fields.Char(string='Coche')
    matricula = fields.Char(string='Matricula')
    incorporacion = fields.Date(string='Fecha de incorporación')
    antiguedad = fields.Integer(string='Antiguedad (años)')

    autoescuela_id = fields.Many2one(
        comodel_name='autoescuela.auytoescuela',
        string='Autoescuela'
    )
    alumno_ids = fields.One2many(
        comodel_name='autoescuela.alumno',
        inverse_name='profesor_id',
        string='Alumnos'
    )
class Alumno(models.Model):
    _name = 'autoescuela.alumno'
    _description = 'Alumno de Autoescuela'

    name = fields.Char(string='Nombre', required=True)
    dni = fields.Char(string='DNI', required=True)
    domicilio = fields.Char(string='Domicilio')
    matricula = fields.Char(string='Matricula')

    autoescuela_id = fields.Many2one(
        comodel_name='autoescuela.autoescuela',
        string='Autoescuela'
    )
    profesor_id = fields.One2many(
        comodel_name='autoescuela.profesor',
        string='Profesor'
    )
    examen_ids = fields.One2many(
        comodel_name='autoescuela.examen',
        inverse_name='alumno_id',
        string='Examenes'
    )

class Examen(models.Model):
    _name = 'autoescuela.examen'
    _description = 'Examen de Autoescuela'

    name = fields.Char(string='Codigo de Examen', required=True, copy=False, readonly=True, default=lambda self: self.env['ir seuqnece'].next_by_code('autoescuela.examen') or 'Nuevo')
    

