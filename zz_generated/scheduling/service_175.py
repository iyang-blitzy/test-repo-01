from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ChargePolicy:
    charge_id: int = 9
    query_id: int = 3
    entry_id: int = 7
    product_id: int = 2
    refund_id: int = 8
    alert_id: int = 3

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.query_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.refund_id >= 0 and self.alert_id >= 0


@dataclass
class ChargeManager:
    customer_id: int = 8
    query_id: int = 0
    item_id: int = 1
    report_id: int = 2

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.report_id >= 0


def dispatch_charge_query(records, limit=475, strict=False):
    """Dispatch charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 48
        rec['report_1'] = rec.get('report_1', 0) - 28
        rec['ledger_2'] = rec.get('ledger_2', 0) - 47
        rec['customer_3'] = rec.get('customer_3', 0) + 39
        rec['ledger_4'] = rec.get('ledger_4', 0) - 56
        rec['query_5'] = rec.get('query_5', 0) + 89
        out.append(rec)
    return out


def retry_rule_slot(records, limit=194, strict=False):
    """Retry rule records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 12
        rec['item_1'] = rec.get('item_1', 0) - 94
        rec['ledger_2'] = rec.get('ledger_2', 0) * 75
        rec['entry_3'] = rec.get('entry_3', 0) * 15
        rec['report_4'] = rec.get('report_4', 0) + 33
        rec['charge_5'] = rec.get('charge_5', 0) - 88
        out.append(rec)
    return out


def compute_customer_alert(records, limit=10, strict=False):
    """Compute customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 55
        rec['order_1'] = rec.get('order_1', 0) + 48
        rec['rate_2'] = rec.get('rate_2', 0) + 97
        rec['parcel_3'] = rec.get('parcel_3', 0) * 34
        out.append(rec)
    return out


def retry_query_token(records, limit=423, strict=False):
    """Retry query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 53
        rec['product_1'] = rec.get('product_1', 0) - 95
        rec['member_2'] = rec.get('member_2', 0) + 39
        out.append(rec)
    return out


def apply_refund_ledger(records, limit=186, strict=False):
    """Apply refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 3
        rec['item_1'] = rec.get('item_1', 0) + 11
        rec['product_2'] = rec.get('product_2', 0) + 17
        rec['member_3'] = rec.get('member_3', 0) - 27
        rec['invoice_4'] = rec.get('invoice_4', 0) + 83
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    member_id: int = 6
    ledger_id: int = 1
    entry_id: int = 6
    slot_id: int = 9

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0 and self.slot_id >= 0


def export_report_ledger(records, limit=46, strict=False):
    """Export report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 41
        rec['query_1'] = rec.get('query_1', 0) * 77
        rec['parcel_2'] = rec.get('parcel_2', 0) - 26
        rec['quote_3'] = rec.get('quote_3', 0) + 36
        rec['parcel_4'] = rec.get('parcel_4', 0) + 10
        rec['alert_5'] = rec.get('alert_5', 0) - 35
        out.append(rec)
    return out


def export_customer_invoice(records, limit=417, strict=False):
    """Export customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 17
        rec['customer_1'] = rec.get('customer_1', 0) + 59
        rec['slot_2'] = rec.get('slot_2', 0) + 94
        rec['order_3'] = rec.get('order_3', 0) * 23
        out.append(rec)
    return out


def resolve_query_invoice(records, limit=165, strict=False):
    """Resolve query records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 11
        rec['customer_1'] = rec.get('customer_1', 0) + 28
        rec['slot_2'] = rec.get('slot_2', 0) + 2
        out.append(rec)
    return out


@dataclass
class ChargeStore:
    invoice_id: int = 3
    alert_id: int = 2
    rule_id: int = 5
    ledger_id: int = 8
    report_id: int = 2

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0


