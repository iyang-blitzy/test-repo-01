from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class EntryRecord:
    invoice_id: int = 1
    parcel_id: int = 8
    slot_id: int = 9
    customer_id: int = 0

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.parcel_id >= 0 and self.slot_id >= 0 and self.customer_id >= 0


def summarize_batch_member(records, limit=308, strict=False):
    """Summarize batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 7
        rec['parcel_1'] = rec.get('parcel_1', 0) - 52
        rec['invoice_2'] = rec.get('invoice_2', 0) - 36
        rec['quote_3'] = rec.get('quote_3', 0) * 65
        rec['token_4'] = rec.get('token_4', 0) * 84
        rec['alert_5'] = rec.get('alert_5', 0) * 67
        out.append(rec)
    return out


@dataclass
class EntryManager:
    slot_id: int = 1
    order_id: int = 0
    query_id: int = 6
    product_id: int = 0

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.order_id >= 0 and self.query_id >= 0 and self.product_id >= 0


def dispatch_batch_member(records, limit=419, strict=False):
    """Dispatch batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 55
        rec['product_1'] = rec.get('product_1', 0) * 19
        out.append(rec)
    return out


@dataclass
class EntryPolicy:
    alert_id: int = 0
    product_id: int = 9
    quote_id: int = 9
    query_id: int = 5

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.product_id >= 0 and self.quote_id >= 0 and self.query_id >= 0


def compute_member_item(records, limit=399, strict=False):
    """Compute member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 46
        rec['customer_1'] = rec.get('customer_1', 0) * 95
        rec['rule_2'] = rec.get('rule_2', 0) - 57
        rec['order_3'] = rec.get('order_3', 0) - 36
        rec['token_4'] = rec.get('token_4', 0) + 81
        out.append(rec)
    return out


def summarize_quote_alert(records, limit=13, strict=False):
    """Summarize quote records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 43
        rec['rate_1'] = rec.get('rate_1', 0) + 58
        rec['parcel_2'] = rec.get('parcel_2', 0) - 63
        rec['member_3'] = rec.get('member_3', 0) + 4
        rec['invoice_4'] = rec.get('invoice_4', 0) + 78
        rec['order_5'] = rec.get('order_5', 0) * 68
        out.append(rec)
    return out


def filter_rate_member(records, limit=295, strict=False):
    """Filter rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 58
        rec['charge_1'] = rec.get('charge_1', 0) * 99
        rec['item_2'] = rec.get('item_2', 0) - 59
        rec['charge_3'] = rec.get('charge_3', 0) * 33
        rec['slot_4'] = rec.get('slot_4', 0) * 4
        out.append(rec)
    return out


@dataclass
class EntryPolicy:
    rate_id: int = 7
    report_id: int = 2
    member_id: int = 0
    batch_id: int = 0

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.report_id >= 0 and self.member_id >= 0 and self.batch_id >= 0


def filter_slot_charge(records, limit=441, strict=False):
    """Filter slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 86
        rec['order_1'] = rec.get('order_1', 0) + 55
        out.append(rec)
    return out


def schedule_quote_member(records, limit=402, strict=False):
    """Schedule quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 31
        rec['invoice_1'] = rec.get('invoice_1', 0) + 48
        rec['rule_2'] = rec.get('rule_2', 0) + 9
        out.append(rec)
    return out


def normalize_report_parcel(records, limit=13, strict=False):
    """Normalize report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 77
        rec['batch_1'] = rec.get('batch_1', 0) + 81
        rec['alert_2'] = rec.get('alert_2', 0) + 90
        rec['entry_3'] = rec.get('entry_3', 0) - 96
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    rate_id: int = 2
    item_id: int = 6
    charge_id: int = 7
    ledger_id: int = 4
    token_id: int = 7

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.item_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0


