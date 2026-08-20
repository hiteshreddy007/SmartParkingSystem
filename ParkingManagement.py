from datetime import datetime

class ParkingManagement:
    def __init__(self):
        self.slots={
            "bike":["B1","B2"],
            "car":["C1","C2"],
            "suv":["S1","S2"],
            "truck":["T1"],
            "electric":["E1","E2"]
        }
        self.base_fee={
            "bike":20,
            "car":40,
            "suv":60,
            "truck":80,
            "electric":40
        }
        self.vehicles={}
        self.vip_slots=["VIP1","VIP2"]

    def get_slot(self,vehicle_type,vip=False):
        occupied=[data["slot"] for data in self.vehicles.values()]

        if vip:
            for slot in self.vip_slots:
                if slot not in occupied:
                    return slot

        for slot in self.slots.get(vehicle_type,[]):
            if slot not in occupied:
                return slot

        return None

    def vehicle_entry(self,vehicle,vehicle_type,entry_time,vip=False,requested_slot=None):
        if vehicle in self.vehicles:
            return False,"Duplicate vehicle"

        if vehicle_type not in self.slots:
            return False,"Invalid vehicle type"

        if requested_slot:
            valid_slots=self.slots[vehicle_type]

            if requested_slot not in valid_slots:
                return False,"Wrong vehicle-slot combination"

            occupied=[data["slot"] for data in self.vehicles.values()]

            if requested_slot in occupied:
                return False,"Slot occupied"

            slot=requested_slot
        else:
            slot=self.get_slot(vehicle_type,vip)

        if slot is None:
            return False,"Parking full"

        self.vehicles[vehicle]={
            "type":vehicle_type,
            "slot":slot,
            "entry":entry_time,
            "vip":vip
        }

        return True,slot

    def calculate_fee(self,vehicle,exit_time,lost_ticket=False,charging=False):
        if vehicle not in self.vehicles:
            return False,0

        data=self.vehicles[vehicle]
        hours=(exit_time-data["entry"]).total_seconds()/3600
        hours=max(1,hours)

        fee=self.base_fee[data["type"]]*hours

        if hours>8:
            fee*=1.5

        if data["vip"]:
            fee*=1.5

        if exit_time.hour>=18 or exit_time.hour<8:
            fee*=1.25

        if lost_ticket:
            fee+=500

        if charging and data["type"]=="electric":
            fee+=100

        return True,round(fee,2)

    def vehicle_exit(self,vehicle,exit_time,lost_ticket=False,charging=False):
        if vehicle not in self.vehicles:
            return False,"Vehicle not found"

        result=self.calculate_fee(vehicle,exit_time,lost_ticket,charging)
        fee=result[1]

        del self.vehicles[vehicle]

        return True,fee

if __name__=="__main__":
    parking=ParkingManagement()

    entry=parking.vehicle_entry(
        "AP01AB1234",
        "car",
        datetime(2026,8,20,10,0)
    )

    print("Vehicle Entry:",entry)
    print("Allocated Slot:",entry[1])

    exit_result=parking.vehicle_exit(
        "AP01AB1234",
        datetime(2026,8,20,13,0)
    )

    print("Vehicle Exit:",exit_result)
    print("Parking Fee:",exit_result[1])
