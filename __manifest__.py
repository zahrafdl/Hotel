<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data>
        <!-- form inherited view -->
        <record id="view_booking_form" model="ir.ui.view">
            <field name="name">booking_form</field>
            <field name="model">sale.order</field>
            <field name="type">form</field>
            <field name="inherit_id" ref="sale.view_order_form"/>
            <field name="arch" type="xml">
                <notebook position="inside">
                    <page id="booking" string="Booking">
                        <group>
                            <group>
                                <field name="date_check_in" />
                                <field name="date_check_out" />
                                <field name="is_booking" />
                                <field name="deposit" />
                            </group>
                            <group>
                            </group>
                        </group>
                    </page>
                </notebook>
                <xpath expr="//header" position="inside">
                    <button string="Check In" type="object" name="action_check_in" />
                    <button string="Check Out" type="object" name="action_check_out" />
                    <button string="Record Deposit" type="object" name="action_record_deposit" />
                </xpath>
            </field>
        </record>
        <!-- action window -->
        <record id="action_booking" model="ir.actions.act_window">
            <field name="name">Booking</field>
            <field name="type">ir.actions.act_window</field>
            <field name="res_model">sale.order</field>
            <field name="context">{"default_is_booking":1}</field>
            <field name="domain">[("is_booking","=",True)]</field>
            <field name="view_mode">list,form</field>
            <field name="help" type="html">
                <p class="oe_view_nocontent_create">
                Click to add a new Booking
                </p><p>

                </p>
            </field>
        </record>

        <menuitem id="menu_booking" name="Booking" parent="hotel_mgmt_menu_1" action="action_booking" sequence="1"/>
    </data>
</odoo>