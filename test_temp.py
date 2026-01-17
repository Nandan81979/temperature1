from temp import classify

def test_cold(): assert classify(10)=="Cold"
def test_normal(): assert classify(25)=="Normal"
def test_hot(): assert classify(40)=="Hot"