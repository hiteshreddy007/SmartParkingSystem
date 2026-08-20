from datetime import datetime
from ParkingManagement import ParkingManagement

def test_full_parking():
    p=ParkingManagement()
    p.vehicle_entry("V1","bike",datetime(2026,8,20,10))
    p.vehicle_entry("V2","bike",datetime(2026,8,20,10))
    result=p.vehicle_entry("V3","bike",datetime(2026,8,20,10))
    print("\nTest 1 - Full Parking:",result)
    assert result[0] is False
    print("PASS")

def test_wrong_vehicle_slot():
    p=ParkingManagement()
    result=p.vehicle_entry(
        "C1","car",datetime(2026,8,20,10),False,"B1"
    )
    print("\nTest 2 - Wrong Vehicle-Slot:",result)
    assert result[0] is False
    print("PASS")

def test_duplicate_vehicle():
    p=ParkingManagement()
    p.vehicle_entry("AP01","car",datetime(2026,8,20,10))
    result=p.vehicle_entry("AP01","car",datetime(2026,8,20,11))
    print("\nTest 3 - Duplicate Vehicle:",result)
    assert result[0] is False
    print("PASS")

def test_lost_ticket():
    p=ParkingManagement()
    p.vehicle_entry("AP02","car",datetime(2026,8,20,10))
    result=p.vehicle_exit(
        "AP02",
        datetime(2026,8,20,12),
        lost_ticket=True
    )
    print("\nTest 4 - Lost Ticket:",result)
    assert result[0] is True
    assert result[1]==580
    print("PASS")

def test_early_exit():
    p=ParkingManagement()
    p.vehicle_entry("AP03","bike",datetime(2026,8,20,10))
    result=p.vehicle_exit(
        "AP03",
        datetime(2026,8,20,10,30)
    )
    print("\nTest 5 - Early Exit:",result)
    assert result[0] is True
    assert result[1]==20
    print("PASS")

def test_overnight_parking():
    p=ParkingManagement()
    p.vehicle_entry(
        "AP04","car",datetime(2026,8,20,20)
    )
    result=p.vehicle_exit(
        "AP04",
        datetime(2026,8,21,8)
    )
    print("\nTest 6 - Overnight Parking:",result)
    assert result[0] is True
    assert result[1]==720
    print("PASS")

def test_peak_hour_pricing():
    p=ParkingManagement()
    p.vehicle_entry(
        "AP05","car",datetime(2026,8,20,18)
    )
    result=p.vehicle_exit(
        "AP05",
        datetime(2026,8,20,20)
    )
    print("\nTest 7 - Peak Pricing:",result)
    assert result[0] is True
    assert result[1]==100
    print("PASS")

def test_ev_charging():
    p=ParkingManagement()
    p.vehicle_entry(
        "EV01","electric",datetime(2026,8,20,10)
    )
    result=p.vehicle_exit(
        "EV01",
        datetime(2026,8,20,12),
        charging=True
    )
    print("\nTest 8 - EV Charging:",result)
    assert result[0] is True
    assert result[1]==180
    print("PASS")

def test_vip_parking():
    p=ParkingManagement()
    result=p.vehicle_entry(
        "VIP01",
        "car",
        datetime(2026,8,20,10),
        vip=True
    )
    print("\nTest 9 - VIP Parking:",result)
    assert result[0] is True
    assert result[1]=="VIP1"
    print("PASS")

if __name__=="__main__":
    test_full_parking()
    test_wrong_vehicle_slot()
    test_duplicate_vehicle()
    test_lost_ticket()
    test_early_exit()
    test_overnight_parking()
    test_peak_hour_pricing()
    test_ev_charging()
    test_vip_parking()

    print("\n==============================")
    print("ALL PARKING QA TESTS PASSED")
    print("==============================")
