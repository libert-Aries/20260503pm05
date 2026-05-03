class BaseConverterLogic:
    @staticmethod
    def validate_input(value, base):
        if not value or value == "-" or value == "+":
            return True
            
        if value.startswith('-') or value.startswith('+'):
            value = value[1:]
            
        if base == 2:
            for c in value:
                if c not in '01':
                    return False
        elif base == 8:
            for c in value:
                if c not in '01234567':
                    return False
        elif base == 10:
            for c in value:
                if not c.isdigit():
                    return False
        elif base == 16:
            for c in value.upper():
                if c not in '0123456789ABCDEF':
                    return False
        return True
    
    @staticmethod
    def convert_from_decimal(decimal_num, base):
        if decimal_num == 0:
            return "0"
        
        is_negative = decimal_num < 0
        if is_negative:
            decimal_num = abs(decimal_num)
        
        if base == 2:
            result = bin(decimal_num)[2:]
        elif base == 8:
            result = oct(decimal_num)[2:]
        elif base == 16:
            result = hex(decimal_num)[2:].upper()
        else:
            result = str(decimal_num)
        
        return "-" + result if is_negative else result
    
    @staticmethod
    def convert_to_decimal(value, base):
        if not value or value == "-" or value == "+":
            return None
        
        is_negative = False
        if value.startswith('-'):
            is_negative = True
            value = value[1:]
        elif value.startswith('+'):
            value = value[1:]
        
        if not value:
            return None
        
        try:
            decimal_num = int(value, base)
            return -decimal_num if is_negative else decimal_num
        except ValueError:
            return None
    
    @staticmethod
    def convert_all_from_decimal(decimal_value):
        decimal_num = BaseConverterLogic.convert_to_decimal(decimal_value, 10)
        if decimal_num is None:
            return None
        
        return {
            'dec': BaseConverterLogic.convert_from_decimal(decimal_num, 10),
            'bin': BaseConverterLogic.convert_from_decimal(decimal_num, 2),
            'oct': BaseConverterLogic.convert_from_decimal(decimal_num, 8),
            'hex': BaseConverterLogic.convert_from_decimal(decimal_num, 16)
        }
    
    @staticmethod
    def convert_all_from_bin(bin_value):
        decimal_num = BaseConverterLogic.convert_to_decimal(bin_value, 2)
        if decimal_num is None:
            return None
        
        return {
            'dec': BaseConverterLogic.convert_from_decimal(decimal_num, 10),
            'bin': bin_value,
            'oct': BaseConverterLogic.convert_from_decimal(decimal_num, 8),
            'hex': BaseConverterLogic.convert_from_decimal(decimal_num, 16)
        }
    
    @staticmethod
    def convert_all_from_oct(oct_value):
        decimal_num = BaseConverterLogic.convert_to_decimal(oct_value, 8)
        if decimal_num is None:
            return None
        
        return {
            'dec': BaseConverterLogic.convert_from_decimal(decimal_num, 10),
            'bin': BaseConverterLogic.convert_from_decimal(decimal_num, 2),
            'oct': oct_value,
            'hex': BaseConverterLogic.convert_from_decimal(decimal_num, 16)
        }
    
    @staticmethod
    def convert_all_from_hex(hex_value):
        decimal_num = BaseConverterLogic.convert_to_decimal(hex_value, 16)
        if decimal_num is None:
            return None
        
        return {
            'dec': BaseConverterLogic.convert_from_decimal(decimal_num, 10),
            'bin': BaseConverterLogic.convert_from_decimal(decimal_num, 2),
            'oct': BaseConverterLogic.convert_from_decimal(decimal_num, 8),
            'hex': hex_value
        }
