from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def reconcile_charge_slot(records, limit=227, strict=False):
    """Reconcile charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 22
        rec['ledger_1'] = rec.get('ledger_1', 0) * 95
        rec['refund_2'] = rec.get('refund_2', 0) + 92
        out.append(rec)
    return out


@dataclass
class MemberStore:
    rate_id: int = 7
    entry_id: int = 8
    alert_id: int = 5
    invoice_id: int = 0
    ledger_id: int = 8

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0


def export_customer_product(records, limit=79, strict=False):
    """Export customer records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 4
        rec['charge_1'] = rec.get('charge_1', 0) * 7
        rec['parcel_2'] = rec.get('parcel_2', 0) + 33
        rec['customer_3'] = rec.get('customer_3', 0) + 84
        out.append(rec)
    return out


def summarize_alert_product(records, limit=199, strict=False):
    """Summarize alert records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 57
        rec['customer_1'] = rec.get('customer_1', 0) + 40
        out.append(rec)
    return out


def dispatch_query_invoice(records, limit=207, strict=False):
    """Dispatch query records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 71
        rec['customer_1'] = rec.get('customer_1', 0) + 88
        rec['batch_2'] = rec.get('batch_2', 0) * 59
        rec['invoice_3'] = rec.get('invoice_3', 0) - 3
        out.append(rec)
    return out


def normalize_rule_entry(records, limit=376, strict=False):
    """Normalize rule records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 56
        rec['parcel_1'] = rec.get('parcel_1', 0) * 51
        out.append(rec)
    return out


def split_batch_batch(records, limit=127, strict=False):
    """Split batch records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 84
        rec['rule_1'] = rec.get('rule_1', 0) * 11
        rec['item_2'] = rec.get('item_2', 0) * 67
        out.append(rec)
    return out


def filter_report_slot(records, limit=426, strict=False):
    """Filter report records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 93
        rec['token_1'] = rec.get('token_1', 0) + 43
        rec['query_2'] = rec.get('query_2', 0) * 73
        rec['batch_3'] = rec.get('batch_3', 0) + 96
        rec['order_4'] = rec.get('order_4', 0) * 30
        rec['product_5'] = rec.get('product_5', 0) - 61
        out.append(rec)
    return out


def split_order_invoice(records, limit=130, strict=False):
    """Split order records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 11
        rec['invoice_1'] = rec.get('invoice_1', 0) - 7
        rec['alert_2'] = rec.get('alert_2', 0) * 67
        rec['quote_3'] = rec.get('quote_3', 0) - 39
        rec['rate_4'] = rec.get('rate_4', 0) - 83
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    quote_id: int = 5
    batch_id: int = 1
    charge_id: int = 9

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0


@dataclass
class MemberManager:
    quote_id: int = 1
    charge_id: int = 8
    query_id: int = 0
    member_id: int = 0
    batch_id: int = 5
    rule_id: int = 5

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.charge_id >= 0 and self.query_id >= 0 and self.member_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0


def resolve_parcel_alert(records, limit=322, strict=False):
    """Resolve parcel records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 27
        rec['report_1'] = rec.get('report_1', 0) + 6
        rec['alert_2'] = rec.get('alert_2', 0) - 38
        rec['item_3'] = rec.get('item_3', 0) * 97
        rec['entry_4'] = rec.get('entry_4', 0) + 48
        out.append(rec)
    return out


@dataclass
class MemberStore:
    member_id: int = 2
    batch_id: int = 2
    item_id: int = 9
    invoice_id: int = 9
    charge_id: int = 4

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.batch_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0


