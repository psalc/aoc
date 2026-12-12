class Wire:
    # Wire registry
    registry = {}

    def __init__(self, name, signal=None):
        self.name = name
        self._signal = signal
        Wire.registry[name] = self

    @property
    def signal(self):
        return self._signal

    @signal.setter
    def signal(self, value):
        self._signal = value

    @classmethod
    def get_by_name(cls, name):
        # Returns wire object if found, or None if it's not in the registry
        return cls.registry.get(name)

    def __repr__(self):
        cls_name = type(self).__name__
        return f"{cls_name}(name={self.name}, signal={self.signal})"

def _and(a, b):
    return a & b

def _or(a, b):
    return a | b

def _rshift(a, b):
    return a >> b

def _lshift(a, b):
    return a << b

def _not(a):
    return ~a

def parse_instruction(line):
    import re

    left, right = line.strip().split(' -> ')

    # right size is simply a wire destination
    wire_destination = Wire(right.strip())

    # sometimes left side is just a scalar to assign wire
    try: 
        val = int(left)
        wire_destination.signal = val
        return None, wire_destination, None

    except ValueError:
        # left side can have multiple wire or scalar inputs
        wire_inputs = []

        left_parts = left.split(' ')
        
        # NOT operation
        if len(left_parts) == 2:
            edge_func = _not
            wire_inputs.append(Wire(left_parts[-1]))

        # All other ops
        else:
            operands = left_parts[0], left_parts[-1]
            print(operands)
            for operand in operands:
                print(operand)
                if re.search(r"^\d+$", operand):
                    wire_inputs.append(int(operand))
                elif re.search(r"^\w+$", operand):
                    print("matched letter regex")
                    wire_inputs.append(Wire(operand))
                else:
                    raise ValueError(f"Expected either all digits or all letters. Got {operand}.")

            match left_parts[1]:
                case "AND":
                    edge_func = _and
                case "OR":
                    edge_func = _or
                case "RSHIFT":
                    edge_func = _rshift
                case "LSHIFT":
                    edge_func = _lshift

    return wire_inputs, wire_destination, edge_func

    