from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.messages import get_messages
from zakaz.models import Tovar, Category, NameTovar, EdinIzm, Postavshik, Proizvoditel, Rol, Fio, User
import sys


class TovarModelTest(TestCase):
    """Тесты для модели Tovar"""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        print("\n" + "=" * 50)
        print("ТЕСТИРОВАНИЕ МОДЕЛИ TOVAR")
        print("=" * 50)

    def setUp(self):
        self.name_tovar = NameTovar.objects.create(name="Телефон")
        self.edin_izm = EdinIzm.objects.create(name="шт")
        self.postavshik = Postavshik.objects.create(name="ООО Поставщик")
        self.proizvoditel = Proizvoditel.objects.create(name="ООО Производитель")
        self.category = Category.objects.create(name="Электроника")

        self.tovar = Tovar.objects.create(
            name=self.name_tovar,
            edin_izm=self.edin_izm,
            price=10000,
            postavshik=self.postavshik,
            proizvoditel=self.proizvoditel,
            category=self.category,
            sale=10,
            quantity=50,
            description="Отличный телефон",
            photo="phone.jpg"
        )
        print(f"\n[SETUP] Создан товар: {self.tovar.name.name}, цена: {self.tovar.price}, скидка: {self.tovar.sale}%")

    def test_discount_price_method(self):
        """Тест метода расчета цены со скидкой"""
        print(f"\n--- Тест 1: Расчет цены со скидкой 10% ---")
        print(f"Исходная цена: {self.tovar.price}")
        print(f"Скидка: {self.tovar.sale}%")
        result = self.tovar.discount_price()
        print(f"Результат: {result}")
        print(f"Ожидалось: 9000")
        self.assertEqual(result, 9000)
        print("✓ Тест пройден: цена со скидкой 10% рассчитана верно")

        print(f"\n--- Тест 2: Расчет цены со скидкой 0% ---")
        self.tovar.sale = 0
        print(f"Скидка: {self.tovar.sale}%")
        result = self.tovar.discount_price()
        print(f"Результат: {result}")
        print(f"Ожидалось: 10000")
        self.assertEqual(result, 10000)
        print("✓ Тест пройден: цена без скидки рассчитана верно")

        print(f"\n--- Тест 3: Расчет цены со скидкой 99% ---")
        self.tovar.sale = 99
        print(f"Скидка: {self.tovar.sale}%")
        result = self.tovar.discount_price()
        print(f"Результат: {result}")
        print(f"Ожидалось: 100")
        self.assertEqual(result, 100)
        print("✓ Тест пройден: цена со скидкой 99% рассчитана верно")


class LoginViewTest(TestCase):
    """Тесты для представления входа"""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        print("\n" + "=" * 50)
        print("ТЕСТИРОВАНИЕ АВТОРИЗАЦИИ")
        print("=" * 50)

    def setUp(self):
        self.client = Client()
        self.login_url = reverse('login')
        print(f"\n[SETUP] URL входа: {self.login_url}")

        # Создаем роли
        self.rol_admin = Rol.objects.create(name="Администратор")
        self.rol_manager = Rol.objects.create(name="Менеджер")
        self.rol_client = Rol.objects.create(name="Авторизированный клиент")
        self.fio = Fio.objects.create(name="Тест Тестов")
        print(f"[SETUP] Созданы роли: Администратор, Менеджер, Клиент")

        # Создаем пользователей
        self.user_admin = User.objects.create(
            rol=self.rol_admin,
            fio=self.fio,
            login="admin",
            password="admin123"
        )
        print(f"[SETUP] Создан администратор: login='admin', пароль='admin123'")

        self.user_manager = User.objects.create(
            rol=self.rol_manager,
            fio=self.fio,
            login="manager",
            password="manager123"
        )
        print(f"[SETUP] Создан менеджер: login='manager', пароль='manager123'")

        self.user_client = User.objects.create(
            rol=self.rol_client,
            fio=self.fio,
            login="client",
            password="client123"
        )
        print(f"[SETUP] Создан клиент: login='client', пароль='client123'")

    def test_admin_login(self):
        """Тест входа администратора"""
        print(f"\n--- Тест: Вход администратора ---")
        print(f"Отправка POST запроса с login='admin', password='admin123'")

        response = self.client.post(self.login_url, {
            'login': 'admin',
            'password': 'admin123'
        })

        print(f"Код ответа: {response.status_code} (ожидается 302 - редирект)")
        print(f"Сессия user_id: {self.client.session.get('user_id')} (ожидается {self.user_admin.id})")
        print(f"Сессия user_login: {self.client.session.get('user_login')} (ожидается 'admin')")
        print(f"Сессия rol_name: {self.client.session.get('rol_name')} (ожидается 'Администратор')")

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.session['user_id'], self.user_admin.id)
        self.assertEqual(self.client.session['user_login'], 'admin')
        self.assertEqual(self.client.session['rol_name'], 'Администратор')
        print("✓ Тест пройден: администратор успешно вошел в систему")

    def test_manager_login(self):
        """Тест входа менеджера"""
        print(f"\n--- Тест: Вход менеджера ---")
        print(f"Отправка POST запроса с login='manager', password='manager123'")

        response = self.client.post(self.login_url, {
            'login': 'manager',
            'password': 'manager123'
        })

        print(f"Код ответа: {response.status_code} (ожидается 302 - редирект)")
        print(f"Сессия user_id: {self.client.session.get('user_id')} (ожидается {self.user_manager.id})")
        print(f"Сессия user_login: {self.client.session.get('user_login')} (ожидается 'manager')")
        print(f"Сессия rol_name: {self.client.session.get('rol_name')} (ожидается 'Менеджер')")

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.session['user_id'], self.user_manager.id)
        self.assertEqual(self.client.session['user_login'], 'manager')
        self.assertEqual(self.client.session['rol_name'], 'Менеджер')
        print("✓ Тест пройден: менеджер успешно вошел в систему")

    def test_client_login(self):
        """Тест входа клиента"""
        print(f"\n--- Тест: Вход клиента ---")
        print(f"Отправка POST запроса с login='client', password='client123'")

        response = self.client.post(self.login_url, {
            'login': 'client',
            'password': 'client123'
        })

        print(f"Код ответа: {response.status_code} (ожидается 302 - редирект)")
        print(f"Сессия user_id: {self.client.session.get('user_id')} (ожидается {self.user_client.id})")
        print(f"Сессия user_login: {self.client.session.get('user_login')} (ожидается 'client')")
        print(f"Сессия rol_name: {self.client.session.get('rol_name')} (ожидается 'Авторизированный клиент')")

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.session['user_id'], self.user_client.id)
        self.assertEqual(self.client.session['user_login'], 'client')
        self.assertEqual(self.client.session['rol_name'], 'Авторизированный клиент')
        print("✓ Тест пройден: клиент успешно вошел в систему")

    def test_invalid_password(self):
        """Тест неверного пароля"""
        print(f"\n--- Тест: Неверный пароль ---")
        print(f"Отправка POST запроса с login='admin', password='wrongpass'")

        response = self.client.post(self.login_url, {
            'login': 'admin',
            'password': 'wrongpass'
        })

        print(f"Код ответа: {response.status_code} (ожидается 200 - страница входа)")
        messages = list(get_messages(response.wsgi_request))
        print(f"Сообщение об ошибке: '{messages[0]}' (ожидается 'Неверный логин или пароль')")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(str(messages[0]), "Неверный логин или пароль")
        print("✓ Тест пройден: неверный пароль отклонен")

    def test_nonexistent_user(self):
        """Тест несуществующего пользователя"""
        print(f"\n--- Тест: Несуществующий пользователь ---")
        print(f"Отправка POST запроса с login='nouser', password='testpass123'")

        response = self.client.post(self.login_url, {
            'login': 'nouser',
            'password': 'testpass123'
        })

        print(f"Код ответа: {response.status_code} (ожидается 200 - страница входа)")
        messages = list(get_messages(response.wsgi_request))
        print(f"Сообщение об ошибке: '{messages[0]}' (ожидается 'Неверный логин или пароль')")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(str(messages[0]), "Неверный логин или пароль")
        print("✓ Тест пройден: несуществующий пользователь отклонен")


class GuestViewTest(TestCase):
    """Тесты для представления гостя"""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        print("\n" + "=" * 50)
        print("ТЕСТИРОВАНИЕ СТРАНИЦЫ ГОСТЯ")
        print("=" * 50)

    def setUp(self):
        self.client = Client()
        self.guest_url = reverse('guest_page')
        print(f"\n[SETUP] URL гостя: {self.guest_url}")

        # Создаем необходимые объекты
        self.category = Category.objects.create(name="Электроника")
        self.name_tovar = NameTovar.objects.create(name="Телефон")
        self.edin_izm = EdinIzm.objects.create(name="шт")
        self.postavshik = Postavshik.objects.create(name="ООО Поставщик")
        self.proizvoditel = Proizvoditel.objects.create(name="ООО Производитель")
        print(f"[SETUP] Созданы категория, название товара, единицы измерения, поставщик, производитель")

        # Создаем товар
        self.tovar = Tovar.objects.create(
            name=self.name_tovar,
            edin_izm=self.edin_izm,
            price=1000,
            postavshik=self.postavshik,
            proizvoditel=self.proizvoditel,
            category=self.category,
            sale=10,
            quantity=5,
            description="Тестовое описание",
            photo="photo.jpg"
        )
        print(f"[SETUP] Создан товар: {self.tovar.description}, цена: {self.tovar.price}, скидка: {self.tovar.sale}%")

    def test_guest_page_loads(self):
        """Тест загрузки страницы гостя"""
        print(f"\n--- Тест: Загрузка страницы гостя ---")
        print(f"GET запрос к {self.guest_url}")

        response = self.client.get(self.guest_url)

        print(f"Код ответа: {response.status_code} (ожидается 200)")
        print(f"Используемый шаблон: {response.templates[0].name} (ожидается 'guest.html')")

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'guest.html')
        print("✓ Тест пройден: страница гостя загружается")

    def test_data_display(self):
        """Тест отображения данных на странице"""
        print(f"\n--- Тест: Отображение данных на странице гостя ---")

        response = self.client.get(self.guest_url)

        # Проверяем контекст
        tovars_count = len(response.context['tovars'])
        print(f"Количество товаров в контексте: {tovars_count} (ожидается 1)")
        self.assertEqual(tovars_count, 1)

        # Проверяем отображение данных
        content = response.content.decode()
        print("\nПроверка содержимого страницы:")
        print(f"Поиск текста 'Тестовое описание': {'найдено' if 'Тестовое описание' in content else 'не найдено'}")
        print(
            f"Поиск текста 'Действующая скидка: 10': {'найдено' if 'Действующая скидка: 10' in content else 'не найдено'}")
        print(f"Поиск текста '900.0': {'найдено' if '900.0' in content else 'не найдено'}")

        self.assertIn("Тестовое описание", content)
        self.assertIn("Действующая скидка: 10", content)
        self.assertIn("900.0", content)
        print("✓ Тест пройден: все данные отображаются корректно")