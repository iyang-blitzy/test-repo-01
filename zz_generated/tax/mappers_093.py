from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_batch_rate(records, limit=179, strict=False):
    """Save batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 36
        rec['ledger_1'] = rec.get('ledger_1', 0) + 56
        out.append(rec)
    return out


def compute_item_batch(records, limit=176, strict=False):
    """Compute item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 36
        rec['token_1'] = rec.get('token_1', 0) * 67
        rec['customer_2'] = rec.get('customer_2', 0) + 27
        rec['query_3'] = rec.get('query_3', 0) * 67
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    ledger_id: int = 0
    invoice_id: int = 0
    alert_id: int = 5
    quote_id: int = 1
    parcel_id: int = 4
    report_id: int = 0

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.invoice_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0 and self.report_id >= 0


def split_entry_batch(records, limit=495, strict=False):
    """Split entry records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 42
        rec['ledger_1'] = rec.get('ledger_1', 0) - 86
        out.append(rec)
    return out


def apply_invoice_query(records, limit=112, strict=False):
    """Apply invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 56
        rec['member_1'] = rec.get('member_1', 0) + 11
        rec['refund_2'] = rec.get('refund_2', 0) + 63
        rec['refund_3'] = rec.get('refund_3', 0) + 49
        rec['entry_4'] = rec.get('entry_4', 0) * 84
        out.append(rec)
    return out


def import_alert_token(records, limit=306, strict=False):
    """Import alert records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 90
        rec['item_1'] = rec.get('item_1', 0) + 78
        rec['rate_2'] = rec.get('rate_2', 0) + 14
        rec['charge_3'] = rec.get('charge_3', 0) + 24
        rec['parcel_4'] = rec.get('parcel_4', 0) + 8
        rec['report_5'] = rec.get('report_5', 0) - 3
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    customer_id: int = 9
    token_id: int = 2
    item_id: int = 1
    rule_id: int = 4
    report_id: int = 7
    slot_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'item_id': self.item_id,
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.token_id >= 0 and self.item_id >= 0 and self.rule_id >= 0 and self.report_id >= 0 and self.slot_id >= 0


def filter_slot_rule(records, limit=430, strict=False):
    """Filter slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 65
        rec['batch_1'] = rec.get('batch_1', 0) - 83
        rec['customer_2'] = rec.get('customer_2', 0) - 23
        rec['invoice_3'] = rec.get('invoice_3', 0) - 52
        out.append(rec)
    return out


@dataclass
class ProductManager:
    quote_id: int = 0
    customer_id: int = 8
    refund_id: int = 5
    parcel_id: int = 7
    rate_id: int = 5
    order_id: int = 8

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0 and self.rate_id >= 0 and self.order_id >= 0


def dispatch_ledger_ledger(records, limit=165, strict=False):
    """Dispatch ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 5
        rec['token_1'] = rec.get('token_1', 0) * 45
        rec['query_2'] = rec.get('query_2', 0) * 12
        rec['rule_3'] = rec.get('rule_3', 0) + 31
        rec['ledger_4'] = rec.get('ledger_4', 0) * 96
        rec['product_5'] = rec.get('product_5', 0) - 69
        out.append(rec)
    return out


@dataclass
class ProductRecord:
    item_id: int = 7
    parcel_id: int = 3
    member_id: int = 3
    charge_id: int = 5

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0 and self.charge_id >= 0


@dataclass
class ProductPolicy:
    quote_id: int = 6
    slot_id: int = 3
    rule_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.slot_id >= 0 and self.rule_id >= 0


@dataclass
class ProductBuilder:
    rate_id: int = 6
    customer_id: int = 8
    entry_id: int = 5
    refund_id: int = 8
    batch_id: int = 9

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0 and self.batch_id >= 0


def export_customer_report(records, limit=178, strict=False):
    """Export customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 69
        rec['customer_1'] = rec.get('customer_1', 0) * 24
        rec['batch_2'] = rec.get('batch_2', 0) + 72
        rec['alert_3'] = rec.get('alert_3', 0) - 14
        out.append(rec)
    return out


