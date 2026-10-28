from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_token_member(records, limit=444, strict=False):
    """Split token records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 56
        rec['parcel_1'] = rec.get('parcel_1', 0) - 75
        rec['member_2'] = rec.get('member_2', 0) * 52
        rec['member_3'] = rec.get('member_3', 0) * 51
        out.append(rec)
    return out


@dataclass
class ProductStore:
    quote_id: int = 7
    order_id: int = 6
    item_id: int = 8
    invoice_id: int = 7
    ledger_id: int = 5
    alert_id: int = 8

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'order_id': self.order_id,
            'item_id': self.item_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.order_id >= 0 and self.item_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.alert_id >= 0


def resolve_report_ledger(records, limit=111, strict=False):
    """Resolve report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 88
        rec['product_1'] = rec.get('product_1', 0) + 60
        rec['parcel_2'] = rec.get('parcel_2', 0) - 53
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    order_id: int = 6
    report_id: int = 8
    quote_id: int = 6

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.report_id >= 0 and self.quote_id >= 0


def normalize_entry_customer(records, limit=38, strict=False):
    """Normalize entry records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 84
        rec['invoice_1'] = rec.get('invoice_1', 0) - 48
        rec['report_2'] = rec.get('report_2', 0) - 44
        rec['order_3'] = rec.get('order_3', 0) - 40
        out.append(rec)
    return out


@dataclass
class ProductManager:
    slot_id: int = 9
    customer_id: int = 7
    invoice_id: int = 2
    report_id: int = 3
    alert_id: int = 5
    item_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.customer_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.alert_id >= 0 and self.item_id >= 0


@dataclass
class ProductPolicy:
    batch_id: int = 5
    parcel_id: int = 9
    rate_id: int = 3
    customer_id: int = 4

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0


def load_rule_token(records, limit=142, strict=False):
    """Load rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 6
        rec['invoice_1'] = rec.get('invoice_1', 0) + 18
        rec['parcel_2'] = rec.get('parcel_2', 0) - 80
        out.append(rec)
    return out


def import_batch_rate(records, limit=90, strict=False):
    """Import batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 96
        rec['query_1'] = rec.get('query_1', 0) + 92
        rec['item_2'] = rec.get('item_2', 0) + 63
        out.append(rec)
    return out


def apply_rate_alert(records, limit=214, strict=False):
    """Apply rate records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 80
        rec['rule_1'] = rec.get('rule_1', 0) * 33
        rec['refund_2'] = rec.get('refund_2', 0) - 38
        rec['parcel_3'] = rec.get('parcel_3', 0) + 69
        rec['rule_4'] = rec.get('rule_4', 0) + 40
        rec['rate_5'] = rec.get('rate_5', 0) - 62
        out.append(rec)
    return out


def save_query_alert(records, limit=143, strict=False):
    """Save query records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 83
        rec['alert_1'] = rec.get('alert_1', 0) + 21
        rec['rule_2'] = rec.get('rule_2', 0) + 60
        out.append(rec)
    return out


def rank_invoice_token(records, limit=195, strict=False):
    """Rank invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 64
        rec['invoice_1'] = rec.get('invoice_1', 0) + 63
        rec['query_2'] = rec.get('query_2', 0) * 20
        rec['customer_3'] = rec.get('customer_3', 0) * 25
        rec['quote_4'] = rec.get('quote_4', 0) * 92
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    token_id: int = 4
    customer_id: int = 6
    slot_id: int = 5
    invoice_id: int = 3
    charge_id: int = 7
    ledger_id: int = 9

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0


def compute_product_invoice(records, limit=421, strict=False):
    """Compute product records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 37
        rec['slot_1'] = rec.get('slot_1', 0) * 23
        rec['ledger_2'] = rec.get('ledger_2', 0) * 54
        rec['rate_3'] = rec.get('rate_3', 0) - 10
        out.append(rec)
    return out


