import cv2
import numpy as np

def get_dishes_from_camera():
    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Can't receive frame (stream end?). Exiting ...")
            break

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        lower_threshold = np.array([0, 0, 0])
        upper_threshold = np.array([180, 255, 255])
        
        mask = cv2.inRange(hsv, lower_threshold, upper_threshold)

        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        for contour in contours:
            
            approx = cv2.approxPolyDP(contour, 0.05 * cv2.arcLength(contour, True), True)

           
            if len(approx) == 0:
                dish = Food('red', 'circle', 'soup')
                dish = Food('yellow', 'circle', 'crispy_chicken')
                dish = Food('pink', 'circle', 'meatballs')
                dish = Food('white', 'circle', 'souffle')
            if len(approx) == 3 :
                dish = Food('blue', 'triangle', 'garlic_bread')
                dish = Food('purple', 'triangle', 'omelet')
                dish = Food('grey', 'triangle', 'fajitas')
                dish = Food('gold', 'triangle', 'cheesecake')
            if len (approx) == 4 :
                dish = Food('green', 'square', 'cheese_platter')
                dish = Food('orange', 'square', 'fish_chips')
                dish = Food('brown', 'square', 'casseroles')
                dish = Food('black', 'square', 'tiramisu')   
                dish.append(dish)


        cv2.imshow('Frame', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    return dish


menu = {
    'soup': 5,
    'cheese_platter': 7,
    'garlic_bread': 4,
    'crispy_chicken': 8,
    'fish_chips': 6,
    'omelet': 5,
    'meatballs': 6,
    'casseroles': 7,
    'fajitas': 7,
    'souffle': 4,
    'tiramisu': 5,
    'cheesecake': 5
}

class Food:
    def __init__(self, color, shape, dish):
        self.color = color
        self.shape = shape
        self.dish = dish
        self.price = menu[dish]

class Customer:
    def __init__(self):
        self.order = []

    def add_to_order(self, food):
        for item in self.order:
            if item.color == food.color and item.shape == food.shape and item.dish == food.dish:
                print("This product is already in your order.")
                return
        self.order.append(food)

    def confirm_order(self):
        total_cost = sum([item.price for item in self.order])
        print(f"Your order is {' '.join([item.dish for item in self.order])}, do you confirm?")
        if input().lower() == 'yes':
            print(f"The total amount you have to pay: {total_cost} TL")

def main():
    customer = Customer()
    table_top = [Food('red', 'circle', 'soup'),
                 Food('green', 'square', 'cheese_platter'),
                 Food('blue', 'triangle', 'garlic_bread'),
                 Food('yellow', 'circle', 'crispy_chicken'),
                 Food('orange', 'square', 'fish_chips'),
                 Food('purple', 'triangle', 'omelet'),
                 Food('pink', 'circle', 'meatballs'),
                 Food('brown', 'square', 'casseroles'),
                 Food('grey', 'triangle', 'fajitas'),
                 Food('white', 'circle', 'souffle'),
                 Food('black', 'square', 'tiramisu'),
                 Food('gold', 'triangle', 'cheesecake')]
    
if __name__ == "__main__":
    main()
    chosen_dishes = get_dishes_from_camera()

    customer = Customer()
    for dish in chosen_dishes:
        customer.add_to_order(dish)

    customer.confirm_order()

    for dish in chosen_dishes:
        customer.add_to_order(dish)

    customer.confirm_order()

if __name__ == "__main__":
    main()