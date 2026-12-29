# Copyright 2025 OpenSynergy Indonesia
# Copyright 2025 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).


class Parser:
    """Sample custom py3o report parser.

    Shows other modules how to write the parser file referenced by the
    ``parser_loc`` field of a py3o report. ``ssi_py3o`` loads the class
    named ``Parser`` from that file and exposes the instance to the
    template as ``parser``.
    """

    def __init__(self, env, document):
        """Store the environment and the records being printed.

        :param env: Odoo environment of the report rendering
        :param document: records being printed
        """
        self.env = env
        self.document = document

    def hello_world(self):
        """Return a greeting that contains the document name.

        :return: greeting string built from ``document.name``
        """
        return "Hello, %s!" % (self.document.name)
