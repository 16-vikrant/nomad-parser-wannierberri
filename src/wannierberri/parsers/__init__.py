from nomad.config.models.plugins import ParserEntryPoint
from pydantic import Field


class NewParserEntryPoint(ParserEntryPoint):
    parameter: int = Field(0, description='Custom configuration parameter')

    def load(self):
        from wannierberri.parsers.parser import WannierBerriParser

<<<<<<< ours
        return WannierBerriParser(**self.dict())
=======
        return NewParser(**self.model_dump())
>>>>>>> theirs


parser_entry_point = NewParserEntryPoint(
    name='WannierBerriParser',
    description='New parser entry point configuration.',
<<<<<<< ours
    mainfile_name_re=r'.*result-SHC_.*\.dat',
    mainfile_content_re='Efermi',
    mainfile_mime_re='text/plain',
=======
    mainfile_name_re=r'.*\.newmainfilename',
>>>>>>> theirs
)
