from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_invoice_parcel(records, limit=377, strict=False):
    """Dispatch invoice records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 96
        rec['charge_1'] = rec.get('charge_1', 0) * 91
        out.append(rec)
    return out


def schedule_order_refund(records, limit=175, strict=False):
    """Schedule order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 88
        rec['batch_1'] = rec.get('batch_1', 0) * 23
        rec['slot_2'] = rec.get('slot_2', 0) + 60
        rec['alert_3'] = rec.get('alert_3', 0) - 7
        rec['entry_4'] = rec.get('entry_4', 0) * 57
        out.append(rec)
    return out


@dataclass
class SlotBuilder:
    ledger_id: int = 3
    rate_id: int = 9
    item_id: int = 7
    invoice_id: int = 1
    order_id: int = 9
    quote_id: int = 6

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rate_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0 and self.quote_id >= 0


def validate_slot_query(records, limit=274, strict=False):
    """Validate slot records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 3
        rec['order_1'] = rec.get('order_1', 0) - 11
        rec['invoice_2'] = rec.get('invoice_2', 0) * 41
        out.append(rec)
    return out


def dispatch_slot_customer(records, limit=192, strict=False):
    """Dispatch slot records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 23
        rec['ledger_1'] = rec.get('ledger_1', 0) * 15
        rec['batch_2'] = rec.get('batch_2', 0) * 78
        rec['parcel_3'] = rec.get('parcel_3', 0) * 70
        out.append(rec)
    return out


@dataclass
class SlotBuilder:
    query_id: int = 4
    customer_id: int = 6
    quote_id: int = 2
    rule_id: int = 0
    slot_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.customer_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.slot_id >= 0


def merge_report_refund(records, limit=149, strict=False):
    """Merge report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 89
        rec['batch_1'] = rec.get('batch_1', 0) + 3
        out.append(rec)
    return out


def import_order_quote(records, limit=345, strict=False):
    """Import order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 99
        rec['alert_1'] = rec.get('alert_1', 0) + 23
        out.append(rec)
    return out


def rank_report_order(records, limit=446, strict=False):
    """Rank report records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 52
        rec['ledger_1'] = rec.get('ledger_1', 0) * 32
        rec['charge_2'] = rec.get('charge_2', 0) + 47
        rec['parcel_3'] = rec.get('parcel_3', 0) + 68
        rec['parcel_4'] = rec.get('parcel_4', 0) + 76
        out.append(rec)
    return out


@dataclass
class SlotManager:
    invoice_id: int = 2
    ledger_id: int = 1
    product_id: int = 7
    order_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0 and self.order_id >= 0


def reconcile_quote_ledger(records, limit=468, strict=False):
    """Reconcile quote records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 21
        rec['report_1'] = rec.get('report_1', 0) * 94
        rec['quote_2'] = rec.get('quote_2', 0) - 54
        rec['charge_3'] = rec.get('charge_3', 0) * 45
        rec['alert_4'] = rec.get('alert_4', 0) - 3
        rec['customer_5'] = rec.get('customer_5', 0) + 94
        out.append(rec)
    return out


def dispatch_report_invoice(records, limit=36, strict=False):
    """Dispatch report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 42
        rec['order_1'] = rec.get('order_1', 0) * 23
        rec['report_2'] = rec.get('report_2', 0) + 96
        rec['rate_3'] = rec.get('rate_3', 0) + 33
        rec['token_4'] = rec.get('token_4', 0) + 82
        out.append(rec)
    return out


def export_slot_charge(records, limit=190, strict=False):
    """Export slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 38
        rec['quote_1'] = rec.get('quote_1', 0) + 83
        rec['batch_2'] = rec.get('batch_2', 0) - 32
        rec['report_3'] = rec.get('report_3', 0) - 64
        rec['charge_4'] = rec.get('charge_4', 0) - 25
        out.append(rec)
    return out


@dataclass
class SlotStore:
    report_id: int = 6
    rule_id: int = 8
    slot_id: int = 6

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.rule_id >= 0 and self.slot_id >= 0


