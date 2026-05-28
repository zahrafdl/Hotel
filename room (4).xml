from odoo.tests.common import TransactionCase
from odoo.addons.hotel_mgmt.tests.common import HotelMgmtCommon

from odoo.exceptions import UserError
from odoo.tests import tagged

import logging
_logger = logging.getLogger(__name__)

@tagged('post_install', '-at_install')
class AmenityTypeTestCase(HotelMgmtCommon):

	def test_smk_amenity_type_count(cls):
		_logger.info(' -------------------- test record count -----------------------------------------')
		cls.assertEqual(
		    4,
		    len(cls.amenity_types)
		)