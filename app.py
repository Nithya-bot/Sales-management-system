# Streamlit Application Development – Login + Role-Based Access Control
import streamlit as st
import mysql.connector
import pandas as pd

# Database Connection
conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='Nithya1@1',
    database='sales'
)

cursor = conn.cursor(dictionary=True)

# Session initialization
if 'logged_in' not in st.session_state:
    st.session_state.logged_in=False

if 'role' not in st.session_state:
    st.session_state.role=None

if 'branch_id' not in st.session_state:
    st.session_state.branch_id=None


# Login Function

def login(username,password):

    query='''
    SELECT * FROM users
    WHERE username=%s
    AND password=%s
    '''

    cursor.execute(query,(username,password))
    user=cursor.fetchone()

    return user


# Login Page
if not st.session_state.logged_in:

    st.title('🔐 Sales Intelligence Hub Login')

    username=st.text_input('Username')
    password=st.text_input('Password',type='password')

    if st.button('Login'):

        user=login(username,password)

        if user:
            st.session_state.logged_in=True
            st.session_state.role=user['role']
            st.session_state.branch_id=user['branch_id']

            st.success('Login Successful')
            st.rerun()

        else:
            st.error('Invalid Username or Password')


# Dashboard Access
else:

    st.sidebar.success("Logged In")

    if st.sidebar.button("Logout"):

        st.session_state.logged_in=False
        st.session_state.role=None
        st.session_state.branch_id=None

        st.rerun()


    st.title("Sales Intelligence Hub Dashboard")

    role=st.session_state.role


    menu=st.sidebar.selectbox(
    "Select Option",
    [
    "Add Sales",
    "Add Payment",
    "Sales Report",
    "Pending Payments",
    "Sales Status",
    "Analytics"
    ]
    )


    # ==================================
    # ADD SALES
    # ==================================

    if menu=="Add Sales":

        st.subheader("Add Sales")

        # SUPER ADMIN
        if role=="Super Admin":

            branch=st.number_input(
            "Enter Branch ID",
            min_value=1,
            step=1
            )

        # ADMIN
        else:

            branch=st.session_state.branch_id

            st.write(
            "Your Branch:",
            branch
            )


        customer=st.text_input(
        "Customer Name"
        )

        mobile=st.text_input(
        "Mobile Number"
        )

        product=st.selectbox(
        "Product",
        ['DS','DA','BA','FSD']
        )

        amount=st.number_input(
        "Gross Sales"
        )


        if st.button("Save Sale"):

            query='''
            INSERT INTO customer_sales
            (
            branch_id,
            date,
            name,
            mobile_number,
            product_name,
            gross_sales,
            status
            )

            VALUES
            (
            %s,
            CURDATE(),
            %s,
            %s,
            %s,
            %s,
            'Open'
            )
            '''

            cursor.execute(
            query,
            (
            branch,
            customer,
            mobile,
            product,
            amount
            )
            )

            conn.commit()

            st.success("Sale Added")


    # ==================================
    # ADD PAYMENT
    # ==================================

    elif menu=="Add Payment":

        st.subheader("Add Payment")

        sale_id=st.number_input(
        "Sale ID",
        step=1
        )

        amount=st.number_input(
        "Amount"
        )

        payment_method=st.selectbox(
        "Payment Method",
        ['Cash','UPI','Card']
        )


        if st.button("Save Payment"):

            insert='''
            INSERT INTO payment_splits
            (
            sale_id,
            payment_date,
            amount_paid,
            payment_method
            )

            VALUES
            (
            %s,
            CURDATE(),
            %s,
            %s
            )
            '''

            cursor.execute(
            insert,
            (
            sale_id,
            amount,
            payment_method
            ))

            conn.commit()

            st.success("Payment Added")


    # ==================================
    # SALES REPORT
    # ==================================

    elif menu=="Sales Report":

        st.subheader("Sales Report")

        # SUPER ADMIN
        if role=="Super Admin":

            branch_filter=st.selectbox(
            "Select Branch",
            ["All",1,2,3,4,5]
            )

            if branch_filter=="All":

                query="""
                SELECT *
                FROM customer_sales
                """

            else:

                query=f"""
                SELECT *
                FROM customer_sales
                WHERE branch_id={branch_filter}
                """

        # ADMIN
        else:

            branch=st.session_state.branch_id

            query=f"""
            SELECT *
            FROM customer_sales
            WHERE branch_id={branch}
            """


        df=pd.read_sql(query,conn)

        st.dataframe(df)


    # ==================================
    # PENDING PAYMENTS
    # ==================================

    elif menu=="Pending Payments":

        st.subheader("Pending Payments")

        # SUPER ADMIN
        if role=="Super Admin":

            query="""
            SELECT *
            FROM customer_sales
            WHERE status='Open'
            """

        # ADMIN
        else:

            branch=st.session_state.branch_id

            query=f"""
            SELECT *
            FROM customer_sales
            WHERE branch_id={branch}
            AND status='Open'
            """


        df=pd.read_sql(query,conn)

        st.dataframe(df)


    # ==================================
    # SALES STATUS
    # ==================================

    elif menu=="Sales Status":

        st.subheader("Sales Status")

        # SUPER ADMIN
        if role=="Super Admin":

            query="""
            SELECT
            sale_id,
            branch_id,
            name,
            gross_sales,
            received_amount,
            pending_amount,
            status
            FROM customer_sales
            """

        # ADMIN
        else:

            branch=st.session_state.branch_id

            query=f"""
            SELECT
            sale_id,
            branch_id,
            name,
            gross_sales,
            received_amount,
            pending_amount,
            status
            FROM customer_sales
            WHERE branch_id={branch}
            """


        df=pd.read_sql(query,conn)

        st.dataframe(df)


    # ==================================
    # ANALYTICS
    # ==================================

    elif menu=="Analytics":

        st.subheader("Financial KPI Summary")

        # SUPER ADMIN
        if role=="Super Admin":

            query="""
            SELECT *
            FROM customer_sales
            """

        # ADMIN
        else:

            branch=st.session_state.branch_id

            query=f"""
            SELECT *
            FROM customer_sales
            WHERE branch_id={branch}
            """


        df=pd.read_sql(query,conn)

        total_sales=df['gross_sales'].sum()

        received_amount=df['received_amount'].sum()

        pending_amount=df['pending_amount'].sum()


        c1,c2,c3=st.columns(3)

        c1.metric(
        "Total Sales",
        f"₹{total_sales}"
        )

        c2.metric(
        "Received Amount",
        f"₹{received_amount}"
        )

        c3.metric(
        "Pending Amount",
        f"₹{pending_amount}"
        )