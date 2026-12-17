import logging
import sys
import unittest

# Налаштування конфігурації логування
logging.basicConfig(filename='example.log', level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
# logging.basicConfig( level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
# logging.StreamHandler(stream=sys.stdout)

# Логування подій різного рівня (DEBUG, INFO, WARNING, ERROR, CRITICAL)
logging.debug('massage: DEBUG')
logging.info('massage: INFO')
logging.warning('massage: WARNING')
logging.error('massage: ERROR')
logging.critical('massage: CRITICAL')


# def setUp():
#     logging.info('--------------setup--------------')
#
#     logging.info('POST /auth, paylod:{login: Oleksii, password:15}')
#     resp = {'status': 401}
#     if resp.get('status') != 200:
#         logging.critical('User has a problem with auth')
#         assert resp.get('status') == 200
#     logging.info('POST /user/, paylod:{name: Oleksii, age:15}')
#     resp_r = {'id': 1, 'name': 'Oleksii', 'age': 15}
#     user_create = resp_r
#
#
# def tearDown():
#     logging.info('--------------setup--------------')
#     logging.info(f'DELETE /user/user_create.get("id"), paylod:(name: Oleksii, age:15)')
#     assert 200 == 200
#
#
# def test_user_get_by_id():
#     logging.info(f'GET /user/user_create.get("id")')
#     logging.info('respose')
#     assert 200 == 200
#
#
#
# def test_user_update_by_id():
#     expeted_element = {'name': 'Ivan', 'age': 25}
#     logging.info(f'PUT /user/user_create.get("id"), paylod:expeted_element')
#     resp_r = expeted_element.copy()
#     assert 200 == 200

    # assertEqual(expeted_element.get('name'), resp_r.get('name'))
    # assertEqual(expeted_element.get('age'), resp_r.get('age'))


# setUp()
# test_user_get_by_id()


 class TestUsersPositive(unittest.TestCase):
    def __init__(self):
      self.session=None
    def setUp(self):
      loggin.info('----------setup----------')
      if self.session is None:
        loggin.info('POST /auth, paylod:{login: Oleksii, password:15}')
        resp = {'status': 401}
        if resp.get('status')!=200:
         assert resp.get('status') == 200
      loggin.critical('user has problem')

      loggin.info('POST /auth, paylod:{name:Oleksii, age:15}')
      resp_r={'id':1, 'name':'Oleksii', 'age':15}
      self.user_create=resp_r

    def tearDown(self):
     logging.info('--------------setup--------------')
     logging.info(f'DELETE /user/user_create.get("id"), paylod:(name: Oleksii, age:15)')
     self.assertEqual(200,200)

     def test_user_get_by_id():
       logging.info(f'GET /user/user_create.get("id")')
       logging.info('respose')
       assert 200 == 200