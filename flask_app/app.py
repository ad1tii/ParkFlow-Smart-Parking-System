import os
import secrets
import sys
from pathlib import Path


# ============================================================
# PROJECT PATH
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


# ============================================================
# IMPORTS
# ============================================================

from datetime import datetime

from werkzeug.security import (
    generate_password_hash,
    check_password_hash,
)

from flask import (
    Flask,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from smart_parking import (
    TOTAL_SLOTS,
    build_vehicle_linked_list,
    build_waiting_queue,
    calculate_parking_fee,
    create_tables,
    get_available_slots,
    get_database,
    run_phase1_algorithms,
    run_phase2_algorithms,
    run_phase4_algorithms,
    vehicle_records_to_dict_list,
    search_parking_records,
    sort_parking_records,
    greedy_parking_allocation,
    parking_fee_dp,
    solve_parking_slot_backtracking,
    run_phase3_verification,
)


# ============================================================
# FLASK APPLICATION
# ============================================================

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

app.secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)


# ============================================================
# LOGIN PROTECTION
# ============================================================

@app.before_request
def require_login():
    public_endpoints = {"home", "register", "login", "static"}

    if request.endpoint in public_endpoints:
        return None

    if "staff_id" not in session:
        flash("Please login first.")
        return redirect(url_for("login"))


# ============================================================
# HOME
# ============================================================

@app.route("/")
def home():

    return redirect(
        url_for("login")
    )


# ============================================================
# REGISTER
# ============================================================

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "POST":

        staff_name = request.form[
            "staff_name"
        ].strip()

        username = request.form[
            "username"
        ].strip()

        password = request.form[
            "password"
        ]

        confirm_password = request.form[
            "confirm_password"
        ]

        if (
            not staff_name
            or not username
            or not password
        ):

            flash(
                "Please fill in all fields."
            )

            return redirect(
                url_for("register")
            )

        if password != confirm_password:

            flash(
                "Passwords do not match."
            )

            return redirect(
                url_for("register")
            )

        connection = get_database()

        try:
            
            password_hash = generate_password_hash(password)
            
            connection.execute("""
                INSERT INTO staff_accounts
                (
                    staff_name,
                    username,
                    password
                )
                VALUES (?, ?, ?)
            """, (
                staff_name,
                username,
                password_hash
            ))

            connection.commit()

        except Exception:

            connection.close()

            flash(
                "Username already exists."
            )

            return redirect(
                url_for("register")
            )

        connection.close()

        flash(
            "Registration successful. "
            "Please login."
        )

        return redirect(
            url_for("login")
        )

    return render_template(
        "register.html"
    )


# ============================================================
# LOGIN
# ============================================================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        username = request.form[
            "username"
        ].strip()

        password = request.form[
            "password"
        ]

        connection = get_database()

        staff = connection.execute("""
            SELECT *
            FROM staff_accounts
            WHERE username = ?
        """, (username,)).fetchone()

        connection.close()

        if staff:
            stored_password = staff["password"]

            password_valid = False

            try:
                password_valid = check_password_hash(
                    stored_password,
                    password
                )
            except (ValueError, TypeError):
                password_valid = False

            # Support an existing plain-text password once, then upgrade it.
            if not password_valid and stored_password == password:
                password_valid = True

                upgraded_password_hash = generate_password_hash(password)
                upgrade_connection = get_database()
                upgrade_connection.execute("""
                    UPDATE staff_accounts
                    SET password = ?
                    WHERE id = ?
                """, (
                    upgraded_password_hash,
                    staff["id"]
                ))
                upgrade_connection.commit()
                upgrade_connection.close()

            if password_valid:
                session.clear()
                session["staff_id"] = staff["id"]
                session["staff_name"] = staff["staff_name"]

                return redirect(
                    url_for("dashboard")
                )

        flash(
            "Invalid username or password."
        )

    return render_template(
        "login.html"
    )


# ============================================================
# LOGOUT
# ============================================================

@app.route("/logout")
def logout():
    session.clear()
    
    flash(
        "You have been logged out."
    )

    return redirect(
        url_for("login")
    )


# ============================================================
# DASHBOARD
# ============================================================

@app.route("/dashboard")
def dashboard():

    connection = get_database()

    # ========================================================
    # PHASE 2 — INTERNAL ALGORITHM EXECUTION
    # ========================================================
    #
    # Phase 2 algorithms operate internally using the
    # actual parking-slot data.
    #
    # They are NOT displayed as a separate website page.
    # ======================================================== 

    # Run the linear-structure, tree/graph, and integrated algorithm
    # checks against the current database without changing its records.
    run_phase1_algorithms(connection)
    run_phase2_algorithms(connection)
    run_phase4_algorithms(connection)

    occupied_records = connection.execute("""
        SELECT *
        FROM parking_records
        WHERE leaving_time IS NULL
    """).fetchall()

    recent_records = connection.execute("""
        SELECT *
        FROM parking_records
        ORDER BY id DESC
        LIMIT 5
    """).fetchall()

    waiting_count = connection.execute("""
        SELECT COUNT(*)
        FROM waiting_queue
    """).fetchone()[0]

    connection.close()

    occupied_slots = len(
        occupied_records
    )

    available_slots = (
        TOTAL_SLOTS
        - occupied_slots
    )

    slots = []

    for number in range(
        1,
        TOTAL_SLOTS + 1
    ):

        slot_name = (
            "A"
            + str(number).zfill(2)
        )

        occupied = False

        for record in occupied_records:

            if (
                record["parking_slot"]
                == slot_name
            ):

                occupied = True
                break

        slots.append({

            "name": slot_name,

            "occupied": occupied

        })

    return render_template(
        "dashboard.html",
        total_slots=TOTAL_SLOTS,
        available_slots=available_slots,
        occupied_slots=occupied_slots,
        waiting_count=waiting_count,
        slots=slots,
        recent_records=recent_records,
    )


# ============================================================
# PARKING MANAGEMENT
# ============================================================

@app.route(
    "/parking",
    methods=["GET", "POST"]
)
def parking():

    connection = get_database()

    # ========================================================
    # VEHICLE ENTRY
    # ========================================================

    if request.method == "POST":

        vehicle_number = "".join(
    request.form["vehicle_number"].upper().split()
)

        owner_name = request.form[
            "owner_name"
        ].strip()

        vehicle_type = request.form[
            "vehicle_type"
        ]

        entry_time = request.form[
            "entry_time"
        ]

        preferred_slot = request.form.get(
            "preferred_slot",
            "Automatic"
        )

        if (
            not vehicle_number
            or not owner_name
            or not entry_time
        ):

            connection.close()

            flash(
                "Please fill in all required fields."
            )

            return redirect(
                url_for("parking")
            )

        # ----------------------------------------------------
        # CHECK ACTIVE VEHICLE
        # ----------------------------------------------------

        existing_vehicle = connection.execute("""
            SELECT *
            FROM parking_records
            WHERE UPPER(REPLACE(vehicle_number, ' ', '')) = ?
        """, (
            vehicle_number,
        )).fetchone()

        if existing_vehicle:

            connection.close()

            flash(
                "This vehicle number has already been registered "
                "and cannot be reused."
            )

            return redirect(
                url_for("parking")
            )

        # ----------------------------------------------------
        # CHECK WAITING QUEUE
        # ----------------------------------------------------

        existing_queue = connection.execute("""
            SELECT *
            FROM waiting_queue
            WHERE UPPER(REPLACE(vehicle_number, ' ', '')) = ?
        """, (
            vehicle_number,
        )).fetchone()

        if existing_queue:

            connection.close()

            flash(
                "This vehicle is already in "
                "the waiting queue."
            )

            return redirect(
                url_for("parking")
            )

        # ----------------------------------------------------
        # AVAILABLE SLOTS
        # ----------------------------------------------------

        available_slots = get_available_slots(
            connection
        )

        # ====================================================
        # PARKING FULL
        # ====================================================

        if not available_slots:

            request_time = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            waiting_queue = build_waiting_queue(
                connection
            )

            waiting_vehicle = {

                "vehicle_number":
                    vehicle_number,

                "owner_name":
                    owner_name,

                "vehicle_type":
                    vehicle_type,

                "request_time":
                    request_time,

            }

            # Phase 1 Queue — ENQUEUE
            waiting_queue.enqueue(
                waiting_vehicle
            )

            connection.execute("""
                INSERT INTO waiting_queue
                (
                    vehicle_number,
                    owner_name,
                    vehicle_type,
                    request_time
                )
                VALUES (?, ?, ?, ?)
            """, (
                vehicle_number,
                owner_name,
                vehicle_type,
                request_time
            ))

            connection.commit()
            connection.close()

            flash(
                "Parking lot is full. "
                + vehicle_number
                + " has been added to "
                + "the waiting queue."
            )

            return redirect(
                url_for("queue")
            )

        # ====================================================
        # PREFERRED SLOT VALIDATION
        # ====================================================

        if preferred_slot == "Automatic":
            allocation = greedy_parking_allocation(
                [{"vehicle_number": vehicle_number}],
                available_slots
            )

            parking_slot = (
                allocation[0]["assigned_slot"]
                if allocation
                else available_slots[0]
            )

        elif preferred_slot in available_slots:
            parking_slot = preferred_slot

        else:
            connection.close()
            flash(
                preferred_slot
                + " is currently unavailable. "
                + "Please select another "
                + "available slot."
            )
            return redirect(url_for("parking"))


        # ====================================================
        # INSERT PARKING RECORD
        # ====================================================

        connection.execute("""
            INSERT INTO parking_records
            (
                vehicle_number,
                owner_name,
                vehicle_type,
                parking_slot,
                entry_time,
                leaving_time
            )
            VALUES (?, ?, ?, ?, ?, NULL)
        """, (
            vehicle_number,
            owner_name,
            vehicle_type,
            parking_slot,
            entry_time
        ))

        connection.commit()
        connection.close()

        flash(
            "Vehicle parked successfully in "
            + parking_slot
            + "."
        )

        return redirect(
            url_for("parking")
        )

    # ========================================================
    # DISPLAY PARKING PAGE
    # ========================================================

    records = connection.execute("""
        SELECT *
        FROM parking_records
        ORDER BY id DESC
    """).fetchall()

    available_slots = get_available_slots(
        connection
    )

    connection.close()

    return render_template(
        "parking.html",
        records=records,
        available_slots=available_slots
    )


# ============================================================
# VEHICLE EXIT / PAYMENT PAGE
# ============================================================

@app.route(
    "/process-exit/<int:record_id>"
)
def process_exit(record_id):

    connection = get_database()

    record = connection.execute("""
        SELECT *
        FROM parking_records
        WHERE id = ?
    """, (
        record_id,
    )).fetchone()

    connection.close()

    if not record:

        flash(
            "Parking record not found."
        )

        return redirect(
            url_for("parking")
        )

    if record["leaving_time"]:

        flash(
            "This vehicle has already exited."
        )

        return redirect(
            url_for("parking")
        )

    try:

        entry_time = datetime.strptime(
            record["entry_time"],
            "%Y-%m-%dT%H:%M"
        )

    except ValueError:

        try:

            entry_time = datetime.strptime(
                record["entry_time"],
                "%Y-%m-%d %H:%M:%S"
            )

        except ValueError:

            flash(
                "Invalid entry time."
            )

            return redirect(
                url_for("parking")
            )

    leaving_time = datetime.now()

    duration_seconds = (
        leaving_time - entry_time
    ).total_seconds()

    duration_minutes = max(
        1,
        int(duration_seconds / 60)
    )

    amount = parking_fee_dp(
    duration_minutes
)

    return render_template(
        "payment.html",
        record=record,
        leaving_time=leaving_time.strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        duration_minutes=duration_minutes,
        amount=amount,
    )


# ============================================================
# COMPLETE PAYMENT
# ============================================================

@app.route(
    "/complete-payment/<int:record_id>",
    methods=["POST"]
)
def complete_payment(record_id):

    payment_method = request.form[
        "payment_method"
    ]

    connection = get_database()

    record = connection.execute("""
        SELECT *
        FROM parking_records
        WHERE id = ?
    """, (
        record_id,
    )).fetchone()

    if not record:

        connection.close()

        flash(
            "Parking record not found."
        )

        return redirect(
            url_for("parking")
        )

    if record["leaving_time"]:

        connection.close()

        flash(
            "This vehicle has already exited."
        )

        return redirect(
            url_for("parking")
        )

    try:

        entry_time = datetime.strptime(
            record["entry_time"],
            "%Y-%m-%dT%H:%M"
        )

    except ValueError:

        entry_time = datetime.strptime(
            record["entry_time"],
            "%Y-%m-%d %H:%M:%S"
        )

    leaving_time = datetime.now()

    duration_seconds = (
        leaving_time - entry_time
    ).total_seconds()

    duration_minutes = max(
        1,
        int(duration_seconds / 60)
    )

    amount = parking_fee_dp(
     duration_minutes
    )

    leaving_time_text = (
        leaving_time.strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    )

    connection.execute("""
        UPDATE parking_records
        SET leaving_time = ?
        WHERE id = ?
    """, (
        leaving_time_text,
        record_id
    ))

    payment_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    connection.execute("""
        INSERT INTO payments
        (
            parking_record_id,
            amount,
            duration_minutes,
            payment_method,
            payment_time,
            payment_status
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        record_id,
        amount,
        duration_minutes,
        payment_method,
        payment_time,
        "Paid"
    ))

    connection.commit()
    connection.close()

    # Phase 1 Queue — DEQUEUE
    assign_next_waiting_vehicle()

    flash(
        "Payment completed. "
        + record["vehicle_number"]
        + " has exited successfully."
    )

    return redirect(
        url_for("parking")
    )


# ============================================================
# ASSIGN NEXT WAITING VEHICLE
# ============================================================

def assign_next_waiting_vehicle():

    connection = get_database()

    available_slots = get_available_slots(
        connection
    )

    if not available_slots:

        connection.close()

        return

    waiting_queue = build_waiting_queue(
        connection
    )

    if waiting_queue.is_empty():

        connection.close()

        return

    # Phase 1 Queue — DEQUEUE
    next_vehicle = waiting_queue.dequeue()

    backtracking_result = solve_parking_slot_backtracking(
    available_slots,
    [next_vehicle["vehicle_number"]]
)

    assigned_slot = next(
    (
        slot
        for slot, vehicle in backtracking_result.items()
        if vehicle == next_vehicle["vehicle_number"]
    ),
    None
)

    if assigned_slot is None:
           connection.close()
           return
    entry_time = datetime.now().strftime(
        "%Y-%m-%dT%H:%M"
    )

    connection.execute("""
        INSERT INTO parking_records
        (
            vehicle_number,
            owner_name,
            vehicle_type,
            parking_slot,
            entry_time,
            leaving_time
        )
        VALUES (?, ?, ?, ?, ?, NULL)
    """, (
        next_vehicle["vehicle_number"],
        next_vehicle["owner_name"],
        next_vehicle["vehicle_type"],
        assigned_slot,
        entry_time
    ))

    connection.execute("""
        DELETE FROM waiting_queue
        WHERE id = (
            SELECT id
            FROM waiting_queue
            WHERE vehicle_number = ?
            ORDER BY id ASC
            LIMIT 1
        )
    """, (
        next_vehicle["vehicle_number"],
    ))

    connection.commit()
    connection.close()


# ============================================================
# VEHICLE RECORDS
# ============================================================

@app.route("/vehicles")
def vehicles():

    connection = get_database()

    # Phase 1 — Linked List
    vehicle_list = build_vehicle_linked_list(
        connection
    )

    records = vehicle_list.traverse()

    connection.close()

    return render_template(
        "vehicles.html",
        records=records
    )


# ============================================================
# WAITING QUEUE PAGE
# ============================================================

@app.route("/queue")
def queue():

    connection = get_database()

    # ========================================================
    # GET CURRENT QUEUE
    # ========================================================

    raw_queue_records = connection.execute("""
        SELECT *
        FROM waiting_queue
        ORDER BY id ASC
    """).fetchall()


    # ========================================================
    # PARKING STATUS
    # ========================================================

    occupied_count = connection.execute("""
        SELECT COUNT(*)
        FROM parking_records
        WHERE leaving_time IS NULL
    """).fetchone()[0]

    queue_count = connection.execute("""
        SELECT COUNT(*)
        FROM waiting_queue
    """).fetchone()[0]

    available_slots_list = get_available_slots(
        connection
    )

    available_count = len(
        available_slots_list
    )


    # ========================================================
    # PREPARE QUEUE DISPLAY DATA
    # ========================================================

    queue_records = []

    current_time = datetime.now()

    for position, vehicle in enumerate(
        raw_queue_records,
        start=1
    ):

        waiting_minutes = 0

        try:

            request_time = datetime.strptime(
                vehicle["request_time"],
                "%Y-%m-%d %H:%M:%S"
            )

            waiting_seconds = (
                current_time - request_time
            ).total_seconds()

            waiting_minutes = max(
                0,
                int(waiting_seconds / 60)
            )

        except (
            ValueError,
            TypeError
        ):

            waiting_minutes = 0

        queue_records.append({

            "id":
                vehicle["id"],

            "vehicle_number":
                vehicle["vehicle_number"],

            "owner_name":
                vehicle["owner_name"],

            "vehicle_type":
                vehicle["vehicle_type"],

            "request_time":
                vehicle["request_time"],

            "position":
                position,

            "waiting_minutes":
                waiting_minutes

        })


    # ========================================================
    # NEXT VEHICLE
    # ========================================================

    next_vehicle = None

    if queue_records:

        next_vehicle = queue_records[0]


    connection.close()


    # ========================================================
    # RENDER QUEUE PAGE
    # ========================================================

    return render_template(
        "queue.html",

        queue_records=queue_records,

        queue_count=queue_count,

        available_slots=available_count,

        occupied_slots=occupied_count,

        total_slots=TOTAL_SLOTS,

        next_vehicle=next_vehicle
    )


# ============================================================
# MANUAL QUEUE ADD
# ============================================================


@app.route(
    "/queue/add",
    methods=["POST"]
)
def add_to_queue():

    vehicle_number = "".join(
        request.form.get(
            "vehicle_number", ""
        ).upper().split()
    )

    owner_name = request.form.get(
        "owner_name", ""
    ).strip()

    vehicle_type = request.form.get(
        "vehicle_type", ""
    )

    if not vehicle_number or not owner_name:

        flash(
            "Please enter all vehicle details."
        )

        return redirect(
            url_for("queue")
        )

    connection = get_database()

    # Check whether vehicle is already registered
    existing_vehicle = connection.execute("""
        SELECT *
        FROM parking_records
        WHERE UPPER(REPLACE(vehicle_number, ' ', '')) = ?
    """, (
        vehicle_number,
    )).fetchone()

    if existing_vehicle:

        connection.close()

        flash(
            "This vehicle number has already been registered "
            "and cannot be reused."
        )

        return redirect(
            url_for("queue")
        )

    # Check whether vehicle is already waiting
    existing_queue = connection.execute("""
        SELECT *
        FROM waiting_queue
        WHERE UPPER(REPLACE(vehicle_number, ' ', '')) = ?
    """, (
        vehicle_number,
    )).fetchone()

    if existing_queue:

        connection.close()

        flash(
            "This vehicle is already in "
            "the waiting queue."
        )

        return redirect(
            url_for("queue")
        )

    # Generate queue request time
    request_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    # Add vehicle to the linked queue
    waiting_queue = build_waiting_queue(
        connection
    )

    waiting_queue.enqueue({

        "vehicle_number": vehicle_number,

        "owner_name": owner_name,

        "vehicle_type": vehicle_type,

        "request_time": request_time,

    })

    # Save vehicle directly in the database queue
    connection.execute("""
        INSERT INTO waiting_queue
        (
            vehicle_number,
            owner_name,
            vehicle_type,
            request_time
        )
        VALUES (?, ?, ?, ?)
    """, (
        vehicle_number,
        owner_name,
        vehicle_type,
        request_time
    ))

    connection.commit()
    connection.close()

    flash(
        vehicle_number
        + " added to the waiting queue."
    )

    return redirect(
        url_for("queue")
    )


# ============================================================
# REMOVE FROM QUEUE
# ============================================================

@app.route(
    "/queue/remove/<int:queue_id>",
    methods=["POST"]
)
def remove_from_queue(queue_id):

    connection = get_database()

    vehicle = connection.execute("""
        SELECT *
        FROM waiting_queue
        WHERE id = ?
    """, (
        queue_id,
    )).fetchone()

    if not vehicle:

        connection.close()

        flash(
            "Queue record not found."
        )

        return redirect(
            url_for("queue")
        )

    connection.execute("""
        DELETE FROM waiting_queue
        WHERE id = ?
    """, (
        queue_id,
    ))

    connection.commit()
    connection.close()

    flash(
        vehicle["vehicle_number"]
        + " removed from the waiting queue."
    )

    return redirect(
        url_for("queue")
    )


# ============================================================
# PHASE 3 — SEARCH & SORT
# ============================================================

@app.route(
    "/search",
    methods=["GET", "POST"]
)
def search():

    connection = get_database()

    records = vehicle_records_to_dict_list(
        connection
    )

    connection.close()


    # ========================================================
    # DEFAULT VALUES
    # ========================================================

    search_result = None

    search_performed = False

    search_term = ""

    search_field = "vehicle_number"

    sorted_records = []

    sort_requested = False

    sort_option = "vehicle_number"


    # ========================================================
    # SEARCH
    # ========================================================

    if request.method == "POST":

        search_field = request.form.get(
            "search_field",
            "vehicle_number"
        )

        search_term = request.form.get(
            "search_value",
            ""
        ).strip()

        search_performed = True

        search_result = search_parking_records(
            records,
            search_field,
            search_term
        )
        
        if search_result and not isinstance(search_result, list):
            search_result = [search_result]

        # Phase 3 — Search verification
        run_phase3_verification(
            records,
            search_field,
            search_term
        )


    # ========================================================
    # SORT
    # ========================================================

    if "sort" in request.args:

        sort_option = request.args.get(
            "sort",
            "vehicle_number"
        )

        allowed_sort_fields = [

            "vehicle_number",

            "owner_name",

            "parking_slot",

            "entry_time"

        ]

        if sort_option not in allowed_sort_fields:

            sort_option = "vehicle_number"

        sorted_records = sort_parking_records(
            records,
            sort_option
        )

        sort_requested = True

        # Phase 3 — Sort verification
        run_phase3_verification(
            records,
            sort_field=sort_option
        )


    return render_template(

        "search.html",

        search_result=search_result,

        search_performed=search_performed,

        search_term=search_term,

        search_field=search_field,

        sorted_records=sorted_records,

        sort_requested=sort_requested,

        sort_option=sort_option

    )


# ============================================================
# REPORTS
# ============================================================

@app.route("/reports")
def reports():

    connection = get_database()

    report_records = connection.execute("""
        SELECT
            parking_records.id,
            parking_records.vehicle_number,
            parking_records.owner_name,
            parking_records.vehicle_type,
            parking_records.parking_slot,
            parking_records.entry_time,
            parking_records.leaving_time,

            payments.amount,
            payments.duration_minutes,
            payments.payment_method,
            payments.payment_time,
            payments.payment_status

        FROM parking_records

        LEFT JOIN payments

        ON parking_records.id
        = payments.parking_record_id

        ORDER BY parking_records.id DESC
    """).fetchall()

    connection.close()

    return render_template(
        "reports.html",
        report_records=report_records
    )


# ============================================================
# APPLICATION START
# ============================================================

if __name__ == "__main__":

    create_tables()

    app.run(
        debug=True
    )