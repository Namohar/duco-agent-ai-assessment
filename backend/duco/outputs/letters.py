def draft_letters():
    body=('For provider/member review—submission does not guarantee authorization or payment.\n\n'
          'Re: Aarav Sen — request for pre-authorization review\n'
          'Planned procedures: CPT 29888 (₹3,50,000) and CPT 29881 (₹1,00,000), per supplied surgeon estimate.\n'
          'Supplied MRI findings: complete ACL tear and medial meniscus tear. These are reported findings, not an independent medical-necessity determination.\n\n'
          'Please review coverage and advise whether authorization is required. Provider/member checklist: confirm diagnosis and codes, date of service, surgeon/facility details, network status, member identifiers, clinical notes, imaging, and any insurer-specific forms. Policy terms and identifiers were not supplied; complete before submission.')
    return {name:body for name in ('Insurer1 / Plan A','Insurer2 / Plan B')}
