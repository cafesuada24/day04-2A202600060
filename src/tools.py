from langchain_core.tools import tool

FLIGHTS_DB = {
    ('Hà Nội', 'Đà Nẵng'): [
        {
            'airline': 'Vietnam Airlines',
            'departure': '06:00',
            'arrival': '07:20',
            'price': 1_450_000,
            'class': 'economy',
        },
        {
            'airline': 'Vietnam Airlines',
            'departure': '14:00',
            'arrival': '15:20',
            'price': 2_800_000,
            'class': 'business',
        },
        {
            'airline': 'VietJet Air',
            'departure': '08:30',
            'arrival': '09:50',
            'price': 890_000,
            'class': 'economy',
        },
        {
            'airline': 'Bamboo Airways',
            'departure': '11:00',
            'arrival': '12:20',
            'price': 1_200_000,
            'class': 'economy',
        },
    ],
    ('Hà Nội', 'Phú Quốc'): [
        {
            'airline': 'Vietnam Airlines',
            'departure': '07:00',
            'arrival': '09:15',
            'price': 2_100_000,
            'class': 'economy',
        },
        {
            'airline': 'VietJet Air',
            'departure': '10:00',
            'arrival': '12:15',
            'price': 1_350_000,
            'class': 'economy',
        },
        {
            'airline': 'VietJet Air',
            'departure': '16:00',
            'arrival': '18:15',
            'price': 1_100_000,
            'class': 'economy',
        },
    ],
    ('Hà Nội', 'Hồ Chí Minh'): [
        {
            'airline': 'Vietnam Airlines',
            'departure': '06:00',
            'arrival': '08:10',
            'price': 1_600_000,
            'class': 'economy',
        },
        {
            'airline': 'VietJet Air',
            'departure': '07:30',
            'arrival': '09:40',
            'price': 950_000,
            'class': 'economy',
        },
        {
            'airline': 'Bamboo Airways',
            'departure': '12:00',
            'arrival': '14:10',
            'price': 1_300_000,
            'class': 'economy',
        },
        {
            'airline': 'Vietnam Airlines',
            'departure': '18:00',
            'arrival': '20:10',
            'price': 3_200_000,
            'class': 'business',
        },
    ],
    ('Hồ Chi Minh', 'Đà Nẵng'): [
        {
            'airline': 'Vietnam Airlines',
            'departure': '09:00',
            'arrival': '10:20',
            'price': 1_300_000,
            'class': 'economy',
        },
        {
            'airline': 'VietJet Air',
            'departure': '13:00',
            'arrival': '14:20',
            'price': 780_000,
            'class': 'economy',
        },
    ],
    ('Hồ Chí Minh', 'Phú Quốc'): [
        {
            'airline': 'Vietnam Airlines',
            'departure': '08:00',
            'arrival': '09:00',
            'price': 1_100_000,
            'class': 'economy',
        },
        {
            'airline': 'VietJet Air',
            'departure': '15:00',
            'arrival': '16:00',
            'price': 650_000,
            'class': 'economy',
        },
    ],
}

HOTELS_DB = {
    'Đà Nẵng': [
        {
            'name': 'Mường Thanh Luxury',
            'stars': 5,
            'price_per_night': 1_800_000,
            'area': 'Mỹ Khê',
            'rating': 4.5,
        },
        {
            'name': 'Sala Danang Beach',
            'stars': 4,
            'price_per_night': 1_200_000,
            'area': 'Mỹ Khê',
            'rating': 4.3,
        },
        {
            'name': 'Fivitel Danang',
            'stars': 3,
            'price_per_night': 650_000,
            'area': 'Son Trà',
            'rating': 4.1,
        },
        {
            'name': 'Memory Hostel',
            'stars': 2,
            'price_per_night': 250_000,
            'area': 'Hải Châu',
            'rating': 4.6,
        },
        {
            'name': "Christina's Homestay",
            'stars': 2,
            'price_per_night': 350_000,
            'area': 'An Thượng',
            'rating': 4.7,
        },
    ],
    'Phú Quốc': [
        {
            'name': 'Vinpearl Resort',
            'stars': 5,
            'price_per_night': 3_500_000,
            'area': 'Bãi Dài',
            'rating': 4.4,
        },
        {
            'name': 'Sol by Meliá',
            'stars': 4,
            'price_per_night': 1_500_000,
            'area': 'Bãi Trường',
            'rating': 4.2,
        },
        {
            'name': 'Lahana Resort',
            'stars': 3,
            'price_per_night': 800_000,
            'area': 'Dương Đông',
            'rating': 4.0,
        },
        {
            'name': '9Station Hostel',
            'stars': 2,
            'price_per_night': 200_000,
            'area': 'Dương Đông',
            'rating': 4.5,
        },
    ],
    'Hồ Chí Minh': [
        {
            'name': 'Rex Hotel',
            'stars': 5,
            'price_per_night': 2_800_000,
            'area': 'Quân 1',
            'rating': 4.3,
        },
        {
            'name': 'Liberty Central',
            'stars': 4,
            'price_per_night': 1_400_000,
            'area': 'Quận 1',
            'rating': 4.1,
        },
        {
            'name': 'Cochin Zen Hotel',
            'stars': 3,
            'price_per_night': 550_000,
            'area': 'Quận 3',
            'rating': 4.4,
        },
        {
            'name': 'The Common Room',
            'stars': 2,
            'price_per_night': 180_000,
            'area': 'Quận 1',
            'rating': 4.6,
        },
    ],
}


def format_currency(amount: str | int | float) -> str:
    return f'{amount:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


@tool
def search_flights(origin: str, destination: str) -> str:
    """
    Tìm kiếm chuyến bay. Gọi công cụ này ngay khi có địa điểm đi và đến.
    Không cần hỏi ngày tháng, hệ thống sẽ tự tìm các chuyến bay gần nhất.

    Params:
    - origin: Thành phố đi. (e.g, Đà Nẵng)
    - destination: Thành phố đến. (e.g, Hồ Chí Minh)

    Return: a
    """
    origin = origin.strip()
    destination = destination.strip()
    flights = FLIGHTS_DB.get((origin, destination), None)
    if flights is None:
        if (destination, origin) not in FLIGHTS_DB:
            return f'Không thể tìm thấy chuyển bay từ {origin} đến {destination}.'
        flights = FLIGHTS_DB[(destination, origin)]

    flight_strings = [
        (
            f'### Hãng: {flight["airline"]}\n'
            f'- **Thời gian khởi hành:** {flight["departure"]} UTC+07\n'
            f'- **Thời gian đến dự kiến:** {flight["arrival"]} UTC+07\n'
            f'- **Giá vé:** {format_currency(flight["price"])}VND\n'
            f'- **Hạng ghế:** {flight["class"]}\n'
            '---'
        )
        for flight in flights
    ]

    return '\n'.join(flight_strings)


@tool
def search_hotels(city: str, max_price_per_night: int | None = None) -> str:
    """Tìm khách sạn tại một địa điểm cụ thể. 
    Gọi ngay khi người dùng nhắc đến tên thành phố/địa danh muốn ở lại.

    Params:
    - city: city name (VD: 'Da Nang', 'Phu Quoc', 'Ho Chi Minh')
    - max_price_per_night: maximum price each night (VND), default unlimited (None).

    Return: a list of hotels with name, rating, price, area.
    """
    city = city.strip()
    if (hotels := HOTELS_DB.get(city)) is None:
        return f'Không tìm thấy khách sạn tại {city}.'

    hotels = [
        (
            f'### Khách sạn: {hotel["name"]}\n'
            f'- **Số sao:** {hotel["stars"]}\n'
            f'- **Khu vực:**: {hotel["area"]}\n'
            f'- **Giá mỗi đêm:** {format_currency(hotel["price_per_night"])}\n'
            f'- **Đánh giá:** {hotel["rating"]}\n'
            '---'
        )
        for hotel in sorted(hotels, key=lambda x: -x['rating'])
        if max_price_per_night is None
        or hotel['price_per_night'] <= max_price_per_night
    ]

    return '\n'.join(hotels)


@tool
def calculate_budget(total_budget: float, expenses: str) -> str:
    """Tính toán chi phí dựa trên tổng kinh phí, và chi phí (format mục đích:số tiền, cách nhau bởi dấu phẩy)."""
    expenses_list = []
    total = 0.0

    try:
        # Split by comma to get individual items
        items = expenses.split(',')

        for item in items:
            if not item.strip():
                continue

            # Split by colon to separate type and amount
            if ':' not in item:
                return "Error: Invalid format. Each item must be 'type:amount'."

            label, amount_str = item.split(':')
            label = label.strip()

            try:
                amount = float(amount_str.strip())
            except ValueError:
                return f"Error: '{amount_str}' is not a valid number."

            expenses_list.append({'type': label, 'amount': amount})
            total += amount

    except Exception as e:
        return f'Error: An unexpected error occurred: {e}'

    remaining = total_budget - total

    table_header = 'Bảng chi phí:\n'
    table_rows = ''.join(
        [f'- {ex["type"]}: {ex["amount"]:.2f}\n' for ex in expenses_list],
    )
    table_rows += '---\n'
    table_rows += f'Tổng chi: {total}, Ngân sách: {total_budget}, Còn lại: {remaining}'

    if remaining < 0:
        table_rows += f'\nVượt quá ngân sách {-remaining} đồng! Cần điều chỉnh.'

    return table_header + table_rows
# if __name__ == '__main__':
#     print(search_flight('Hồ Chí Minh', 'Phú Quốc'))
#     print(search_hotel('Hồ Chí Minh', 2_000_000))
#     print(calculate_budget(20, "Food:12.50, Transport:5.00, Coffee:3.75"))
