<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data>
        <!-- report qweb view -->
        <record id="action_report_smk_room" model="ir.actions.report">
            <field name="name">Room</field>
            <field name="model">smk.room</field>
            <field name="report_type">qweb-pdf</field>
            <field name="report_name">hotel_mgmt.smk_room_report</field>
            <field name="report_file">hotel_mgmt.smk_room_report</field>
            <field name="print_report_name">object.name</field>
            <field name="binding_model_id" ref="hotel_mgmt.model_smk_room"/>
            <field name="binding_type">report</field>
        </record>
        <!-- document template -->
        <template id="hotel_mgmt.smk_room_report_document" >
            <t t-call="web.external_layout">
                <t t-set="doc" t-value="doc.with_context({'lang': lang})"/>
                <div class="page">
                    <h2>
                        Room: <span t-field="doc.name"/>
                    </h2>
                    <div class="row mt32 mb32">
                        <div class="col-auto mw-100 mb-2">
                            <strong>Is Available</strong>
                            <p class="m-0" t-field="doc.is_available" />
                        </div>
                        <div class="col-auto mw-100 mb-2">
                            <strong>Description</strong>
                            <p class="m-0" t-field="doc.description" />
                        </div>
                        <div class="col-auto mw-100 mb-2">
                            <strong>Image</strong>
                            <img alt="" title="image" class="m-0" style="width:100px" t-attf-src="data:image/*;base64,{{doc.image}}" />
                        </div>
                        <div class="col-auto mw-100 mb-2">
                            <strong>Amenity</strong>
                            <p class="m-0" t-field="doc.amenity_ids"/>
                        </div>
                        <div class="col-auto mw-100 mb-2">
                            <strong>Room Type</strong>
                            <p class="m-0" t-field="doc.room_type_id"/>
                        </div>
                    </div>
                </div>
                <div class="oe_structure"/>
            </t>
        </template>

        <!-- main template -->
        <template id="hotel_mgmt.smk_room_report">
            <t t-call="web.html_container">
                <t t-foreach="docs" t-as="doc">
                    <t t-set="lang" t-value="doc.create_uid.lang"/>
                    <t t-call="hotel_mgmt.smk_room_report_document" />
                </t>
            </t>
        </template>

    </data>
</odoo>