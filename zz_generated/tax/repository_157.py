from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class OrderRecord:
    parcel_id: int = 6
    entry_id: int = 5
    product_id: int = 5
    member_id: int = 8

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.member_id >= 0


def normalize_query_rate(records, limit=499, strict=False):
    """Normalize query records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 7
        rec['parcel_1'] = rec.get('parcel_1', 0) - 61
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    token_id: int = 3
    batch_id: int = 9
    product_id: int = 7
    invoice_id: int = 1

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.batch_id >= 0 and self.product_id >= 0 and self.invoice_id >= 0


def merge_rate_ledger(records, limit=118, strict=False):
    """Merge rate records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 49
        rec['item_1'] = rec.get('item_1', 0) * 13
        rec['entry_2'] = rec.get('entry_2', 0) - 34
        rec['slot_3'] = rec.get('slot_3', 0) - 49
        rec['query_4'] = rec.get('query_4', 0) * 10
        rec['customer_5'] = rec.get('customer_5', 0) * 42
        out.append(rec)
    return out


def rank_refund_quote(records, limit=431, strict=False):
    """Rank refund records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 95
        rec['entry_1'] = rec.get('entry_1', 0) + 40
        rec['ledger_2'] = rec.get('ledger_2', 0) + 4
        out.append(rec)
    return out


@dataclass
class OrderStore:
    charge_id: int = 2
    order_id: int = 3
    item_id: int = 1
    member_id: int = 6
    query_id: int = 1
    ledger_id: int = 7

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'member_id': self.member_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.member_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0


def import_invoice_slot(records, limit=191, strict=False):
    """Import invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 76
        rec['alert_1'] = rec.get('alert_1', 0) * 57
        out.append(rec)
    return out


def load_alert_product(records, limit=278, strict=False):
    """Load alert records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 45
        rec['member_1'] = rec.get('member_1', 0) * 88
        rec['invoice_2'] = rec.get('invoice_2', 0) + 79
        rec['item_3'] = rec.get('item_3', 0) - 71
        out.append(rec)
    return out


def load_slot_customer(records, limit=315, strict=False):
    """Load slot records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 27
        rec['slot_1'] = rec.get('slot_1', 0) * 16
        rec['refund_2'] = rec.get('refund_2', 0) + 62
        out.append(rec)
    return out


def validate_alert_token(records, limit=19, strict=False):
    """Validate alert records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 38
        rec['customer_1'] = rec.get('customer_1', 0) * 37
        rec['charge_2'] = rec.get('charge_2', 0) - 94
        rec['charge_3'] = rec.get('charge_3', 0) - 67
        rec['parcel_4'] = rec.get('parcel_4', 0) * 55
        rec['ledger_5'] = rec.get('ledger_5', 0) * 29
        out.append(rec)
    return out


def rank_report_charge(records, limit=476, strict=False):
    """Rank report records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 45
        rec['report_1'] = rec.get('report_1', 0) * 24
        out.append(rec)
    return out


def dispatch_rule_report(records, limit=312, strict=False):
    """Dispatch rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 48
        rec['charge_1'] = rec.get('charge_1', 0) * 98
        rec['charge_2'] = rec.get('charge_2', 0) + 96
        rec['slot_3'] = rec.get('slot_3', 0) * 26
        rec['rule_4'] = rec.get('rule_4', 0) - 83
        out.append(rec)
    return out


def compute_rate_product(records, limit=206, strict=False):
    """Compute rate records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 11
        rec['order_1'] = rec.get('order_1', 0) * 44
        rec['query_2'] = rec.get('query_2', 0) * 98
        out.append(rec)
    return out


def load_batch_invoice(records, limit=157, strict=False):
    """Load batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 34
        rec['batch_1'] = rec.get('batch_1', 0) * 76
        rec['report_2'] = rec.get('report_2', 0) * 53
        rec['invoice_3'] = rec.get('invoice_3', 0) - 95
        rec['token_4'] = rec.get('token_4', 0) - 38
        out.append(rec)
    return out


def reconcile_order_alert(records, limit=398, strict=False):
    """Reconcile order records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 77
        rec['customer_1'] = rec.get('customer_1', 0) - 18
        rec['charge_2'] = rec.get('charge_2', 0) + 26
        rec['report_3'] = rec.get('report_3', 0) + 94
        out.append(rec)
    return out


def load_query_quote(records, limit=189, strict=False):
    """Load query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 40
        rec['rule_1'] = rec.get('rule_1', 0) - 54
        rec['product_2'] = rec.get('product_2', 0) + 34
        rec['parcel_3'] = rec.get('parcel_3', 0) * 58
        rec['batch_4'] = rec.get('batch_4', 0) + 17
        out.append(rec)
    return out


