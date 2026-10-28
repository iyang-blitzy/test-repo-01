from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_charge_alert(records, limit=77, strict=False):
    """Compute charge records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 46
        rec['parcel_1'] = rec.get('parcel_1', 0) + 81
        rec['ledger_2'] = rec.get('ledger_2', 0) - 15
        rec['token_3'] = rec.get('token_3', 0) - 54
        rec['report_4'] = rec.get('report_4', 0) * 86
        rec['rule_5'] = rec.get('rule_5', 0) * 45
        out.append(rec)
    return out


@dataclass
class MemberManager:
    refund_id: int = 6
    token_id: int = 9
    ledger_id: int = 3
    entry_id: int = 7
    charge_id: int = 5

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0 and self.charge_id >= 0


@dataclass
class MemberPolicy:
    order_id: int = 3
    alert_id: int = 0
    slot_id: int = 4
    batch_id: int = 9

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0


@dataclass
class MemberBuilder:
    rule_id: int = 7
    slot_id: int = 0
    ledger_id: int = 5
    parcel_id: int = 3

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.slot_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0


def import_token_order(records, limit=287, strict=False):
    """Import token records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 99
        rec['rule_1'] = rec.get('rule_1', 0) + 29
        rec['entry_2'] = rec.get('entry_2', 0) - 86
        rec['rule_3'] = rec.get('rule_3', 0) * 3
        out.append(rec)
    return out


def reconcile_token_ledger(records, limit=485, strict=False):
    """Reconcile token records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 73
        rec['rate_1'] = rec.get('rate_1', 0) + 86
        rec['slot_2'] = rec.get('slot_2', 0) + 16
        rec['item_3'] = rec.get('item_3', 0) + 36
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    item_id: int = 6
    invoice_id: int = 7
    product_id: int = 1
    quote_id: int = 4

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0 and self.quote_id >= 0


def resolve_entry_customer(records, limit=234, strict=False):
    """Resolve entry records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 67
        rec['charge_1'] = rec.get('charge_1', 0) * 19
        rec['invoice_2'] = rec.get('invoice_2', 0) * 80
        rec['parcel_3'] = rec.get('parcel_3', 0) * 23
        rec['batch_4'] = rec.get('batch_4', 0) - 97
        out.append(rec)
    return out


def apply_token_entry(records, limit=435, strict=False):
    """Apply token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 14
        rec['invoice_1'] = rec.get('invoice_1', 0) - 33
        rec['parcel_2'] = rec.get('parcel_2', 0) - 11
        rec['order_3'] = rec.get('order_3', 0) * 78
        rec['refund_4'] = rec.get('refund_4', 0) + 16
        rec['token_5'] = rec.get('token_5', 0) + 98
        out.append(rec)
    return out


