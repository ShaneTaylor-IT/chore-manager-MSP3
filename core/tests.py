from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Household, Member, Chore
from datetime import date

# Create your tests here.

class MemberModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword'
        )

        self.household = Household.objects.create(
            name='testhousehold',
            owner=self.user
        )

        self.member = Member.objects.create(
            user=self.user,
            household=self.household,
            display_name='Test_Member',
            role='member'
        )

    def test_member_creation(self):

        self.assertEqual(self.member.user.username, 'testuser')
        self.assertEqual(self.member.household.name, 'testhousehold')
        self.assertEqual(self.member.display_name, 'Test_Member')
        self.assertEqual(self.member.role, 'member')

    def test_member_str_method(self):
        self.assertEqual(str(self.member), 'Test_Member')

    def test_household_str_method(self):
        self.assertEqual(str(self.household), 'testhousehold')

    def test_chore_creation(self):
        chore = Chore.objects.create(
            household=self.household,
            assigned_member=self.member,
            title='Wash Dishes',
            category='kitchen',
            due_date=date.today()
        )

        self.assertEqual(chore.title, 'Wash Dishes')
        self.assertEqual(chore.category, 'kitchen')
        self.assertEqual(chore.assigned_member, self.member)
        self.assertEqual(chore.household, self.household)
        self.assertFalse(chore.completed)

    def test_chore_completed(self):
        chore = Chore.objects.create(
            household=self.household,
            assigned_member=self.member,
            title='Hover the living room',
            category='living_room',
            due_date=date.today()
        )

        self.assertFalse(chore.completed)

        chore.completed = True
        chore.save()

        self.assertTrue(chore.completed)

class dashboardViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword'
        )

        self.household = Household.objects.create(
            name='testhousehold',
            owner=self.user
        )

        self.member = Member.objects.create(
            user=self.user,
            household=self.household,
            display_name='Test_Member',
            role='member'
        )

    def test_dashboard_view(self):
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('dashboard'))

        self.assertEqual(response.status_code, 200)

class UnauthenticatedAccessTest(TestCase):
    def test_unauthenticated_access(self):
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302)