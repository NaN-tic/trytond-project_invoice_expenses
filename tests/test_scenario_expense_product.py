import unittest

from proteus import Model
from trytond.modules.company.tests.tools import create_company
from trytond.tests.test_tryton import drop_db
from trytond.tests.tools import activate_modules


class TestExpenseProduct(unittest.TestCase):

    def setUp(self):
        drop_db()
        super().setUp()

    def tearDown(self):
        drop_db()
        super().tearDown()

    def test(self):
        activate_modules('project_invoice_expenses', create_company)
        Template = Model.get('product.template')
        Uom = Model.get('product.uom')
        Work = Model.get('project.work')

        unit, = Uom.find([('name', '=', 'Unit')])
        hour, = Uom.find([('name', '=', 'Hour')])
        material = Template(name='Material', default_uom=unit)
        material.save()
        service = Template(name='Service', type='service', default_uom=hour)
        service.save()

        project = Work(name='Project', type='project')
        expense = project.expenses.new(quantity=2)
        expense.product, = material.products
        self.assertEqual(expense.uom, unit)
        self.assertEqual(expense.uom_category, unit.category)
        expense.product = None
        self.assertIsNone(expense.uom_category)
        expense.product, = service.products
        self.assertEqual(expense.uom, hour)
        self.assertEqual(expense.uom_category, hour.category)

        project.save()
        saved, = project.expenses
        self.assertEqual(saved.uom, hour)
        self.assertEqual(saved.uom_category, hour.category)
