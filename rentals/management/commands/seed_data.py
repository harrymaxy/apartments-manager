from datetime import date
from django.core.management.base import BaseCommand
from rentals.models import Landlord, Building, House, Tenant, RentRecord, Payment


class Command(BaseCommand):
    help = 'Seed the database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')

        # Clear existing data
        Payment.objects.all().delete()
        RentRecord.objects.all().delete()
        Tenant.objects.all().delete()
        House.objects.all().delete()
        Building.objects.all().delete()
        Landlord.objects.all().delete()

        # Landlords
        landlord1 = Landlord.objects.create(
            name='James Mwangi',
            phone='0722100200',
            email='james.mwangi@email.com',
        )
        landlord2 = Landlord.objects.create(
            name='Sarah Otieno',
            phone='0733200300',
            email='sarah.otieno@email.com',
        )
        landlord3 = Landlord.objects.create(
            name='Peter Kamau',
            phone='0711300400',
            email='peter.kamau@email.com',
        )

        # Buildings
        building1 = Building.objects.create(
            name='Sunrise Apartments', address='45 Kimathi Street, Nairobi', landlord=landlord1
        )
        building2 = Building.objects.create(
            name='Green Valley Flats', address='12 Oginga Odinga Rd, Kisumu', landlord=landlord1
        )
        building3 = Building.objects.create(
            name='Hilltop Residences', address='78 Moi Avenue, Mombasa', landlord=landlord2
        )
        building4 = Building.objects.create(
            name='Lake View Courts', address='3 Kenyatta Lane, Nakuru', landlord=landlord3
        )

        # Houses
        houses = {}
        for building, numbers in [
            (building1, ['A1', 'A2', 'A3', 'B1', 'B2']),
            (building2, ['101', '102', '103']),
            (building3, ['G1', 'G2', 'F1', 'F2', 'F3', 'F4']),
            (building4, ['1A', '1B', '2A', '2B']),
        ]:
            for num in numbers:
                houses[f"{building.name}-{num}"] = House.objects.create(
                    house_number=num, building=building
                )

        # Rent Records (showing price changes over time)
        h1 = houses['Sunrise Apartments-A1']
        RentRecord.objects.create(house=h1, amount=15000, start_date=date(2023, 1, 1), end_date=date(2024, 6, 30))
        RentRecord.objects.create(house=h1, amount=18000, start_date=date(2024, 7, 1))

        h2 = houses['Sunrise Apartments-A2']
        RentRecord.objects.create(house=h2, amount=15000, start_date=date(2023, 1, 1), end_date=date(2025, 1, 31))
        RentRecord.objects.create(house=h2, amount=20000, start_date=date(2025, 2, 1))

        h3 = houses['Green Valley Flats-101']
        RentRecord.objects.create(house=h3, amount=12000, start_date=date(2024, 1, 1))

        h4 = houses['Hilltop Residences-G1']
        RentRecord.objects.create(house=h4, amount=25000, start_date=date(2023, 6, 1), end_date=date(2025, 5, 31))
        RentRecord.objects.create(house=h4, amount=28000, start_date=date(2025, 6, 1))

        h5 = houses['Lake View Courts-1A']
        RentRecord.objects.create(house=h5, amount=10000, start_date=date(2024, 3, 1))

        # Tenants
        tenant1 = Tenant.objects.create(
            full_name='Alice Wanjiku',
            id_number='29384756',
            phone='0700111222',
            email='alice.w@email.com',
            emergency_contact_name='Bob Wanjiku',
            emergency_contact_phone='0700333444',
            house=h1,
        )
        tenant2 = Tenant.objects.create(
            full_name='David Ochieng',
            id_number='31245678',
            phone='0712555666',
            email='david.o@email.com',
            emergency_contact_name='Mary Ochieng',
            emergency_contact_phone='0712777888',
            house=h2,
        )
        tenant3 = Tenant.objects.create(
            full_name='Grace Njeri',
            id_number='28765432',
            phone='0723999000',
            email='grace.n@email.com',
            house=h3,
        )
        tenant4 = Tenant.objects.create(
            full_name='Hassan Omar',
            id_number='33456789',
            phone='0734111222',
            email='hassan.o@email.com',
            emergency_contact_name='Fatma Omar',
            emergency_contact_phone='0734333444',
            house=h4,
        )
        tenant5 = Tenant.objects.create(
            full_name='Lucy Akinyi',
            id_number='30123456',
            phone='0745555666',
            house=h5,
        )

        # Payments
        payments_data = [
            (tenant1, h1, 18000, date(2026, 5, 5), 'mobile_money'),
            (tenant1, h1, 18000, date(2026, 6, 3), 'mobile_money'),
            (tenant1, h1, 18000, date(2026, 7, 1), 'bank_transfer'),
            (tenant2, h2, 20000, date(2026, 5, 10), 'bank_transfer'),
            (tenant2, h2, 20000, date(2026, 6, 8), 'bank_transfer'),
            (tenant2, h2, 20000, date(2026, 7, 7), 'mobile_money'),
            (tenant3, h3, 12000, date(2026, 6, 1), 'cash'),
            (tenant3, h3, 12000, date(2026, 7, 2), 'mobile_money'),
            (tenant4, h4, 28000, date(2026, 6, 15), 'bank_transfer'),
            (tenant4, h4, 28000, date(2026, 7, 14), 'bank_transfer'),
            (tenant5, h5, 10000, date(2026, 5, 20), 'cash'),
            (tenant5, h5, 10000, date(2026, 6, 18), 'cash'),
            (tenant5, h5, 10000, date(2026, 7, 15), 'mobile_money'),
        ]

        for tenant, house, amount, pay_date, method in payments_data:
            Payment.objects.create(
                tenant=tenant, house=house, amount=amount,
                payment_date=pay_date, payment_method=method,
            )

        self.stdout.write(self.style.SUCCESS(
            f'Done! Created: '
            f'{Landlord.objects.count()} landlords, '
            f'{Building.objects.count()} buildings, '
            f'{House.objects.count()} houses, '
            f'{Tenant.objects.count()} tenants, '
            f'{RentRecord.objects.count()} rent records, '
            f'{Payment.objects.count()} payments'
        ))
