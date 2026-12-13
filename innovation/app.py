
import streamlit as st
import oracledb


# ============================================================
# 1. DATABASE CONFIGURATION
# ============================================================

HOST = "localhost"
PORT = 1521
SERVICE = "tue_29129_janvier_evtstyle_db"
USERNAME = "JANVIER_ADMIN"


def get_connection(password):
    dsn = oracledb.makedsn(
        HOST,
        PORT,
        service_name=SERVICE
    )

    return oracledb.connect(
        user=USERNAME,
        password=password,
        dsn=dsn
    )


def get_count(cursor, table_name):
    allowed_tables = {
        "CUSTOMER",
        "PRODUCT",
        "PRODUCT_VARIANT",
        "REVIEW"
    }

    if table_name not in allowed_tables:
        raise ValueError("Invalid table name")

    cursor.execute(
        f"SELECT COUNT(*) FROM {table_name}"
    )

    return cursor.fetchone()[0]


def fetch_all(connection, query, params=None):
    cursor = connection.cursor()

    try:
        cursor.execute(query, params or {})
        return cursor.fetchall()
    finally:
        cursor.close()


# ============================================================
# 2. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="EventStyle | Fashion Management",
    page_icon="👔",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 3. EVENTSTYLE DESIGN SYSTEM
# ============================================================

st.markdown("""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap'
);

:root {
    --charcoal: #292824;
    --stone: #E9E5DF;
    --ivory: #FAF8F4;
    --plum: #62516D;
    --taupe: #A18B79;
    --border: #D8D1C8;
}

.stApp {
    background-color: var(--ivory);
    color: var(--charcoal);
    font-family: 'DM Sans', sans-serif;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: var(--charcoal) !important;
    font-weight: 500 !important;
}

p, label, li {
    color: var(--charcoal);
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] {
    background-color: var(--stone);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: var(--charcoal) !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    font-weight: 500;
}

.stButton > button,
.stFormSubmitButton > button {
    background-color: var(--plum) !important;
    color: white !important;
    border: 1px solid var(--plum) !important;
    border-radius: 6px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: var(--charcoal) !important;
    border-color: var(--charcoal) !important;
}

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: white !important;
    color: var(--charcoal) !important;
    border: 1px solid var(--border) !important;
}

[data-baseweb="select"] {
    background-color: white !important;
}

[data-baseweb="select"] * {
    color: var(--charcoal) !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 7px;
}

[data-testid="stCaptionContainer"] {
    color: var(--plum) !important;
}

hr {
    border-color: var(--border) !important;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 4. APPLICATION HEADER
# ============================================================

st.title("EventStyle")

st.markdown(
    "<p style='color:#62516D; "
    "font-family:DM Sans,sans-serif; "
    "font-size:13px; "
    "font-weight:600; "
    "letter-spacing:2.5px; "
    "margin-top:-15px;'>"
    "FASHION MANAGEMENT SYSTEM"
    "</p>",
    unsafe_allow_html=True
)


st.divider()


# ============================================================
# 5. SIDEBAR AND DATABASE CONNECTION
# ============================================================

st.sidebar.markdown("""
<h2 style="
    font-family: 'Playfair Display', serif;
    color: #292824;
    font-size: 27px;
    margin-bottom: 0;
">
    EventStyle
</h2>

<p style="
    color: #62516D;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 600;
">
    MANAGEMENT STUDIO
</p>
""", unsafe_allow_html=True)

st.sidebar.divider()
st.sidebar.subheader("Database Connection")

password = st.sidebar.text_input(
    "Oracle Database Password",
    type="password",
    key="oracle_password"
)

if st.sidebar.button(
    "Connect to Oracle",
    use_container_width=True
):
    try:
        test_connection = get_connection(password)
        test_connection.close()

        st.session_state["db_password"] = password
        st.session_state["connected"] = True

        st.sidebar.success("Connected successfully!")

    except Exception as error:
        st.session_state["connected"] = False
        st.sidebar.error(f"Connection failed: {error}")


if st.session_state.get("connected", False):

    st.sidebar.success("Database connected")

    if st.sidebar.button(
        "Disconnect",
        use_container_width=True
    ):
        st.session_state["connected"] = False
        st.session_state.pop("db_password", None)
        st.rerun()

else:
    st.sidebar.warning("Database not connected")


# ============================================================
# 6. NAVIGATION
# ============================================================

st.sidebar.divider()
st.sidebar.subheader("Navigation")

pages = [
    "Dashboard",
    "Customers",
    "Products",
    "Reviews",
    "Register Review"
]

page = st.sidebar.radio(
    "Select a page",
    pages,
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.caption(
    "EventStyle | Fashion Management"
)


# ============================================================
# 7. CHECK DATABASE CONNECTION
# ============================================================

if not st.session_state.get("connected", False):

    st.title("Welcome to EventStyle")

    st.write(
        "Your fashion management workspace for "
        "customers, products and reviews."
    )

    st.info(
        "Connect to your Oracle database using "
        "the sidebar to access the system."
    )

    st.stop()


# ============================================================
# 8. OPEN DATABASE CONNECTION
# ============================================================

connection = None
cursor = None

try:

    connection = get_connection(
        st.session_state["db_password"]
    )

    cursor = connection.cursor()

    st.caption(
        f"Connected to {SERVICE.upper()} as {USERNAME}"
    )


    # ========================================================
    # 9. DASHBOARD
    # ========================================================

    if page == "Dashboard":

        st.header("Dashboard")

        st.write(
            "An overview of the fashion management database."
        )

        columns = st.columns(4)

        dashboard_tables = [
            ("CUSTOMER", "Customers"),
            ("PRODUCT", "Products"),
            ("PRODUCT_VARIANT", "Product Variants"),
            ("REVIEW", "Reviews")
        ]

        for column, (table, label) in zip(
            columns,
            dashboard_tables
        ):

            count = get_count(cursor, table)

            with column:

                st.html(f"""
                    <div style="
                        background-color: #E9E5DF;
                        border: 1px solid #D8D1C8;
                        border-radius: 10px;
                        padding: 20px;
                        min-height: 125px;
                        box-sizing: border-box;
                        font-family: 'DM Sans', sans-serif;
                    ">
                        <div style="
                            color: #62516D;
                            font-size: 14px;
                            font-weight: 600;
                            margin-bottom: 12px;
                        ">
                            {label}
                        </div>

                        <div style="
                            color: #292824;
                            font-size: 32px;
                            font-weight: 700;
                            line-height: 1.2;
                        ">
                            {count:,}
                        </div>
                    </div>
                """)

        st.divider()

        st.subheader("Management Studio")

        st.write(
            "EventStyle connects customer measurements, "
            "fashion products, product variants and customer "
            "reviews through a live Oracle database."
        )

        st.caption(
            "Select a section from the navigation panel."
        )


    # ========================================================
    # 10. CUSTOMERS
    # ========================================================

    elif page == "Customers":

        st.header("Customer Directory")

        total = get_count(cursor, "CUSTOMER")

        st.metric(
            "Registered Customers",
            f"{total:,}"
        )

        search_id = st.text_input(
            "Search Customer",
            placeholder="Enter customer ID"
        )

        if search_id.strip():

            rows = fetch_all(
                connection,
                """
                SELECT customer_id
                FROM customer
                WHERE customer_id LIKE :search
                ORDER BY customer_id
                FETCH FIRST 100 ROWS ONLY
                """,
                {"search": f"%{search_id.strip()}%"}
            )

        else:

            rows = fetch_all(
                connection,
                """
                SELECT customer_id
                FROM customer
                ORDER BY customer_id
                FETCH FIRST 25 ROWS ONLY
                """
            )

        st.caption(
            f"Showing {len(rows)} customer records"
        )

        st.dataframe(
            [
                {"Customer ID": row[0]}
                for row in rows
            ],
            use_container_width=True,
            hide_index=True
        )


    # ========================================================
    # 11. PRODUCTS
    # ========================================================

    elif page == "Products":

        st.header("Product Catalogue")

        total = get_count(cursor, "PRODUCT")

        st.metric(
            "Total Products",
            f"{total:,}"
        )

        search_id = st.text_input(
            "Search Product",
            placeholder="Enter product ID"
        )

        if search_id.strip():

            rows = fetch_all(
                connection,
                """
                SELECT
                    p.product_id,
                    COUNT(pv.variant_id) AS total_variants
                FROM product p
                LEFT JOIN product_variant pv
                    ON p.product_id = pv.product_id
                WHERE p.product_id LIKE :search
                GROUP BY p.product_id
                ORDER BY p.product_id
                FETCH FIRST 100 ROWS ONLY
                """,
                {"search": f"%{search_id.strip()}%"}
            )

        else:

            rows = fetch_all(
                connection,
                """
                SELECT
                    p.product_id,
                    COUNT(pv.variant_id) AS total_variants
                FROM product p
                LEFT JOIN product_variant pv
                    ON p.product_id = pv.product_id
                GROUP BY p.product_id
                ORDER BY p.product_id
                FETCH FIRST 25 ROWS ONLY
                """
            )

        st.caption(
            f"Showing {len(rows)} products"
        )

        st.dataframe(
            [
                {
                    "Product ID": row[0],
                    "Available Variants": row[1]
                }
                for row in rows
            ],
            use_container_width=True,
            hide_index=True
        )


    # ========================================================
    # 12. REVIEWS
    # ========================================================

    elif page == "Reviews":

        st.header("Customer Reviews")

        total = get_count(cursor, "REVIEW")

        st.metric(
            "Total Reviews",
            f"{total:,}"
        )

        col1, col2 = st.columns(2)

        with col1:

            selected_fit = st.selectbox(
                "Filter by Fit",
                ["All", "fit", "small", "large"]
            )

        with col2:

            selected_rating = st.selectbox(
                "Minimum Rating",
                ["All", 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
            )

        conditions = []
        params = {}

        if selected_fit != "All":
            conditions.append("fit = :fit")
            params["fit"] = selected_fit

        if selected_rating != "All":
            conditions.append("rating >= :rating")
            params["rating"] = selected_rating

        where_clause = ""

        if conditions:
            where_clause = "WHERE " + " AND ".join(conditions)

        rows = fetch_all(
            connection,
            f"""
            SELECT
                review_id,
                variant_id,
                category_id,
                fit,
                rating,
                review_date,
                review_summary,
                DBMS_LOB.SUBSTR(review_text, 1000, 1)
            FROM review
            {where_clause}
            ORDER BY review_date DESC, review_id DESC
            FETCH FIRST 50 ROWS ONLY
            """,
            params
        )

        st.caption(
            f"Displaying {len(rows)} matching reviews "
            "(maximum 50)"
        )

        st.dataframe(
            [
                {
                    "Review ID": row[0],
                    "Variant ID": row[1],
                    "Category ID": row[2],
                    "Fit": row[3],
                    "Rating": row[4],
                    "Date": row[5],
                    "Summary": row[6],
                    "Review": row[7]
                }
                for row in rows
            ],
            use_container_width=True,
            hide_index=True
        )


    # ========================================================
    # 13. REGISTER REVIEW
    # ========================================================

    elif page == "Register Review":

        st.header("Register a Customer Review")

        st.write(
            "Submit a customer review through the "
            "PKG_EVENTSTYLE.REGISTER_REVIEW PL/SQL procedure."
        )

        st.info(
            "Enter a valid customer ID and product ID "
            "from your Oracle database."
        )

        customer_id = st.text_input(
            "Customer ID",
            placeholder="Example: 100011"
        )

        product_id = st.text_input(
            "Product ID",
            placeholder="Example: 2260466"
        )

        variants = []

        if product_id.strip():

            variants = fetch_all(
                connection,
                """
                SELECT variant_id, size_code
                FROM product_variant
                WHERE product_id = :product_id
                ORDER BY variant_id
                """,
                {"product_id": product_id.strip()}
            )

            if not variants:
                st.warning(
                    "No variants found for this Product ID."
                )

        occasions = fetch_all(
            connection,
            """
            SELECT occasion_id, occasion_name
            FROM occasion
            ORDER BY occasion_id
            """
        )

        if variants and occasions:

            variant_options = [
                (int(row[0]), row[1])
                for row in variants
            ]

            selected_variant = st.selectbox(
                "Product Variant",
                variant_options,
                format_func=lambda item:
                    f"Variant {item[0]} - Size {item[1]}"
            )

            categories = fetch_all(
                connection,
                """
                SELECT
                    c.category_id,
                    c.category_name
                FROM product_variant pv
                JOIN product_category pc
                    ON pv.product_id = pc.product_id
                JOIN category c
                    ON pc.category_id = c.category_id
                WHERE pv.variant_id = :variant_id
                ORDER BY c.category_name
                """,
                {"variant_id": selected_variant[0]}
            )

            if not categories:

                st.warning(
                    "No categories are linked to this variant."
                )

            else:

                category_options = [
                    (int(row[0]), row[1])
                    for row in categories
                ]

                occasion_options = [
                    (int(row[0]), row[1])
                    for row in occasions
                ]

                with st.form("review_registration_form"):

                    st.subheader("Review Details")

                    selected_category = st.selectbox(
                        "Category",
                        category_options,
                        format_func=lambda item:
                            f"{item[1]} (ID: {item[0]})"
                    )

                    selected_occasion = st.selectbox(
                        "Occasion",
                        occasion_options,
                        format_func=lambda item: item[1]
                    )

                    fit = st.selectbox(
                        "How did the product fit?",
                        ["fit", "small", "large"]
                    )

                    rating = st.slider(
                        "Rating",
                        min_value=1,
                        max_value=10,
                        value=8
                    )

                    review_summary = st.text_input(
                        "Review Summary",
                        max_chars=200
                    )

                    review_text = st.text_area(
                        "Review Details"
                    )

                    submitted = st.form_submit_button(
                        "Submit Review"
                    )

                if submitted:

                    if not customer_id.strip():

                        st.error("Customer ID is required.")

                    else:

                        procedure_cursor = connection.cursor()

                        try:

                            procedure_cursor.callproc(
                                "PKG_EVENTSTYLE.REGISTER_REVIEW",
                                [
                                    customer_id.strip(),
                                    selected_variant[0],
                                    selected_category[0],
                                    selected_occasion[0],
                                    fit,
                                    rating,
                                    review_summary or None,
                                    review_text or None
                                ]
                            )

                            connection.commit()

                            st.success(
                                "Review registered successfully!"
                            )

                            st.info(
                                "The Oracle PL/SQL package "
                                "processed the review."
                            )

                        except oracledb.Error as error:

                            connection.rollback()

                            st.error(
                                f"Review submission failed: {error}"
                            )

                        finally:
                            procedure_cursor.close()

        elif not occasions:

            st.warning(
                "No occasions are available in the database."
            )


except oracledb.Error as error:

    st.error(
        f"Oracle database error: {error}"
    )

except Exception as error:

    st.error(
        f"Application error: {error}"
    )

finally:

    if cursor is not None:
        cursor.close()

    if connection is not None:
        connection.close()
