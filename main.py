from factory import ShapeFactory

if __name__ == "__main__":
    shape1 = ShapeFactory.get_shape("circle")
    shape1.draw()

    shape2 = ShapeFactory.get_shape("square")
    shape2.draw()
