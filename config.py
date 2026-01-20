import configparser

class CustomConfigParser(configparser.ConfigParser):
    """
    A custom ConfigParser that handles description files in toml format.
    ...

    Attributes
    ----------
    config : configparser.ConfigParser
        The configparser object that handles the configuration file.

    Methods
    -------
    get(section, option, *, raw=False, vars=None, fallback=configparser._UNSET):
        Overrides the get() method to remove double-quotes from around values.

    Example
    -------
    >>> config = CustomConfigParser()
    >>> config.read('config.toml')
    >>> value = config.get('Section', 'option')
    >>> print(value)
    """
    
    def __init__(self, *args, **kwargs):
        # Initialize the ConfigParserLabVIEW object, overriding defaults of ConfigParser.

        # disable interpolation - it's a very non-standard and pythonic feature
        kwargs['interpolation'] = configparser.ExtendedInterpolation()

        # disable since we need flexibility instead of strict validation
        kwargs['strict'] = True

        # call parent (ConfigParser) constructor
        super().__init__(*args, **kwargs)

    def get(self, section, option, *, raw=False, vars=None, fallback=configparser._UNSET):
        # Override the get() method to remove double-quotes from around values.
        try:
            value = super().get(section, option, raw=raw, vars=vars, fallback=fallback)
            return value.replace('"', '')
        except configparser.NoOptionError:
            raise ValueError(f'Option {option} not found in section {section}')
        except configparser.NoSectionError:
            raise ValueError(f'Section {section} not found')