from flask import Flask, render_template, request
# Absolute imports pointing cleanly to the models package folder
from models.passenger import Passenger
from models.bus import Bus
from models.driver import Driver
from models.route import Route
from models.notification import Notification
from models.ticket import Ticket
from models.payment import Payment
from models.gPSDevice import GPSDevice
from models.admin import Admin
from models.schedule import Schedule  # 👈 Imported our brand new class!

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/simulate', methods=['POST'])
def simulate():
    name = request.form.get('name')
    email = request.form.get('email')
    
    # 1. User & Passenger Models
    passenger = Passenger()
    passenger.register(user_id=101, name=name, email=email)
    
    # 2. Track 4 Buses on the Kathmandu Ring Road
    bus_1 = Bus(bus_id=1234, driver_name="A", location_name="Kalanki Intersection", lat=27.6938, lng=85.2813)
    bus_2 = Bus(bus_id=2345, driver_name="B", location_name="Chabahil Chowk", lat=27.7172, lng=85.3480)
    bus_3 = Bus(bus_id=3456, driver_name="C", location_name="Satdobato Roundabout", lat=27.6562, lng=85.3254)
    bus_4 = Bus(bus_id=4567, driver_name="D", location_name="Gongabu Bus Park (Machha Pokhari)", lat=27.7319, lng=85.3117)
    
    active_buses = [
        {"id": bus_1.busId, "driver": bus_1.driverName, "location": bus_1.currentLocation, "lat": bus_1.lat, "lng": bus_1.lng},
        {"id": bus_2.busId, "driver": bus_2.driverName, "location": bus_2.currentLocation, "lat": bus_2.lat, "lng": bus_2.lng},
        {"id": bus_3.busId, "driver": bus_3.driverName, "location": bus_3.currentLocation, "lat": bus_3.lat, "lng": bus_3.lng},
        {"id": bus_4.busId, "driver": bus_4.driverName, "location": bus_4.currentLocation, "lat": bus_4.lat, "lng": bus_4.lng}
    ]
    
    # 3. Create active schedules using our new Schedule model
    sched_1 = Schedule(schedule_id=501, bus_id=1234, route_name="Ring Road Loop", departure_time="07:00 AM", status="On Time")
    sched_2 = Schedule(schedule_id=502, bus_id=2345, route_name="Ring Road Loop", departure_time="07:30 AM", status="Delayed (10 mins)")
    sched_3 = Schedule(schedule_id=503, bus_id=3456, route_name="Ring Road Loop", departure_time="08:00 AM", status="On Time")
    sched_4 = Schedule(schedule_id=504, bus_id=4567, route_name="Ring Road Loop", departure_time="08:30 AM", status="Boarding")
    
    # Format schedule details using the class method
    schedules_data = [
        {"id": sched_1.scheduleId, "bus": sched_1.busId, "time": sched_1.departureTime, "status": sched_1.status, "detail": sched_1.getScheduleDetails()},
        {"id": sched_2.scheduleId, "bus": sched_2.busId, "time": sched_2.departureTime, "status": sched_2.status, "detail": sched_2.getScheduleDetails()},
        {"id": sched_3.scheduleId, "bus": sched_3.busId, "time": sched_3.departureTime, "status": sched_3.status, "detail": sched_3.getScheduleDetails()},
        {"id": sched_4.scheduleId, "bus": sched_4.busId, "time": sched_4.departureTime, "status": sched_4.status, "detail": sched_4.getScheduleDetails()}
    ]
    
    # GPS Device Model simulation
    gps = GPSDevice()
    gps.deviceId = 9009
    gps_tracking_log = gps.sendLocation(bus_1.currentLocation)
    
    # Passenger methods
    tracking_output = passenger.viewBusLocation(bus_1.currentLocation)
    booking_output = passenger.bookTicket("Ring Road Circuit Route")
    cancellation_output = passenger.cancelTicket()
    
    # Driver Model
    driver = Driver()
    driver.driverId = 44
    driver_alert = driver.sendEmergencyAlert()
    
    # Route Model
    route = Route()
    route.routeId = 10
    fare_result = route.calculateFare()
    
    # Payment Model
    payment = Payment()
    payment.paymentId = 55501
    payment_output = payment.processPayment(float(fare_result))
    
    # Admin Model
    admin = Admin()
    admin.adminId = 1
    admin_route_log = admin.manageRoutes("Kathmandu Ring Road Loop")
    admin_driver_log = admin.manageDrivers(bus_1.busId)
    
    # Notification Model
    notifier = Notification()
    notification_result = notifier.sendNotification("Buses and timetables are synchronized.")
    
    return render_template(
        'dashboard.html',
        passenger_name=passenger.name,
        passenger_email=passenger.email,
        tracking_info=tracking_output,
        booking_info=booking_output,
        cancellation_info=cancellation_output,
        driver_alert=driver_alert,
        fare_result=fare_result,
        gps_log=gps_tracking_log,
        payment_info=payment_output,
        admin_route=admin_route_log,
        admin_driver=admin_driver_log,
        notification_result=notification_result,
        buses=active_buses,
        schedules=schedules_data  # 👈 Passing schedules to UI
    )

if __name__ == '__main__':
    app.run(debug=True)