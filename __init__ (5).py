<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <data>
        <!-- action window -->
        <record id="action_account_move" model="ir.actions.act_window">
            <field name="name">Account Move</field>
            <field name="type">ir.actions.act_window</field>
            <field name="res_model">account.move</field>
            <field name="view_mode">list,form</field>
            <field name="help" type="html">
                <p class="oe_view_nocontent_create">
                Click to add a new Account Move
                </p><p>

                </p>
            </field>
        </record>

    </data>
</odoo>