
KNOWLEDGE_BASE = [

    {
        "database": "sample",
        "topic": "Revenue calculation",
        "content": """
        Total revenue, sales, earnings and customer
        spending are calculated using:

        SUM(orders.quantity * products.price)

        Join orders and products using product_id.
        Currency is US dollars.
        """
    },

    {
        "database": "sample",
        "topic": "Customer analytics",
        "content": """
        To calculate customer spending, join customers,
        orders and products.

        Group by customers.customer_id and customers.name.

        Use SUM(orders.quantity * products.price)
        to calculate customer spending.
        """
    },

    {
        "database": "sample",
        "topic": "Product analytics",
        "content": """
        Product prices are stored in products.price.

        Units sold are calculated using
        SUM(orders.quantity).

        Join orders and products using product_id
        for product-level sales analysis.
        """
    },

    {
        "database": "olist",
        "topic": "Revenue and sales",
        "content": """
        Merchandise revenue is calculated using
        SUM(order_items.price).

        Monetary values are in Brazilian reais (BRL).

        Freight charges are stored separately in
        order_items.freight_value.

        Do not confuse merchandise revenue
        with customer payments.
        """
    },

    {
        "database": "olist",
        "topic": "Customer analytics",
        "content": """
        customer_id identifies a customer record
        associated with an order.

        customer_unique_id identifies an individual
        customer across multiple orders.

        Use COUNT(DISTINCT customer_unique_id)
        to count unique customers.
        """
    },

    {
        "database": "olist",
        "topic": "Delivery performance",
        "content": """
        Delivery duration in days is calculated using:

        julianday(order_delivered_customer_date)
        - julianday(order_purchase_timestamp)

        Filter delivered orders and exclude missing
        delivery timestamps.
        """
    },

    {
        "database": "olist",
        "topic": "Customer reviews",
        "content": """
        Customer satisfaction is measured using
        reviews.review_score.

        Review scores range from 1 to 5.

        Use AVG(review_score) for average satisfaction.

        Join reviews and orders using order_id.
        """
    },

    {
        "database": "olist",
        "topic": "Payment analytics",
        "content": """
        Payment information is stored in payments.

        payment_type identifies the payment method.

        payment_value contains the payment amount.

        An order can have multiple payment records.

        Avoid multiplying revenue when joining
        payments and order_items.
        """
    },

    {
        "database": "olist",
        "topic": "Product categories",
        "content": """
        Product categories are stored in
        products.product_category_name.

        Join category_translation using
        product_category_name to retrieve
        product_category_name_english.

        Product names are not available.
        """
    },

    {
        "database": "olist",
        "topic": "Order status",
        "content": """
        Order status is stored in orders.order_status.

        Delivered orders have order_status = 'delivered'.

        Use COUNT(DISTINCT order_id) when counting
        orders after joining one-to-many tables.

        The dataset contains historical data
        from 2016 to 2018.
        """
    },

    {
        "database": "weather",
        "topic": "Latest weather and temperature",
        "content": """
        For current weather comparisons, retrieve
        the latest observation_time for each city.

        Do not compare historical maximum temperatures
        when the user asks about current weather.

        Temperature is stored in temperature_c.
        """
    },

    {
        "database": "weather",
        "topic": "Weather measurements",
        "content": """
        temperature_c is measured in Celsius.

        humidity_percent represents relative humidity.

        wind_speed_kmh is measured in kilometers
        per hour.

        precipitation_mm is measured in millimeters.

        Fahrenheit conversion:

        temperature_c * 9.0 / 5.0 + 32
        """
    },

    {
        "database": "weather",
        "topic": "Weather freshness",
        "content": """
        observation_time represents the weather
        data timestamp in UTC.

        fetched_at represents when the API data
        was retrieved.

        Stored weather estimates may not be current.

        Do not predict future weather using
        historical observations.
        """
    },

    {
        "database": "uploaded",
        "topic": "Uploaded dataset analytics",
        "content": """
        Uploaded CSV and Excel datasets are stored
        in the uploaded_data table.

        Use only columns available in the schema.

        Do not assume currency, measurement units
        or business definitions.

        Handle missing values appropriately.
        """
    }

]
