from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_alert_ledger(records, limit=479, strict=False):
    """Filter alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 36
        rec['customer_1'] = rec.get('customer_1', 0) - 46
        rec['batch_2'] = rec.get('batch_2', 0) + 76
        rec['batch_3'] = rec.get('batch_3', 0) * 80
        rec['rate_4'] = rec.get('rate_4', 0) - 50
        rec['quote_5'] = rec.get('quote_5', 0) * 30
        out.append(rec)
    return out


@dataclass
class CustomerBuilder:
    customer_id: int = 7
    member_id: int = 3
    product_id: int = 6
    rate_id: int = 6
    slot_id: int = 8
    item_id: int = 0

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'member_id': self.member_id,
            'product_id': self.product_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.member_id >= 0 and self.product_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0 and self.item_id >= 0


def apply_batch_batch(records, limit=469, strict=False):
    """Apply batch records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 74
        rec['customer_1'] = rec.get('customer_1', 0) + 30
        rec['parcel_2'] = rec.get('parcel_2', 0) - 48
        rec['report_3'] = rec.get('report_3', 0) - 28
        rec['alert_4'] = rec.get('alert_4', 0) - 12
        rec['token_5'] = rec.get('token_5', 0) * 98
        out.append(rec)
    return out


def export_rule_refund(records, limit=155, strict=False):
    """Export rule records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 56
        rec['rate_1'] = rec.get('rate_1', 0) - 56
        rec['quote_2'] = rec.get('quote_2', 0) * 94
        rec['product_3'] = rec.get('product_3', 0) - 73
        out.append(rec)
    return out


def load_customer_rate(records, limit=219, strict=False):
    """Load customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 84
        rec['invoice_1'] = rec.get('invoice_1', 0) - 34
        rec['ledger_2'] = rec.get('ledger_2', 0) + 15
        rec['product_3'] = rec.get('product_3', 0) - 15
        out.append(rec)
    return out


def reconcile_rule_report(records, limit=115, strict=False):
    """Reconcile rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 25
        rec['batch_1'] = rec.get('batch_1', 0) - 48
        rec['token_2'] = rec.get('token_2', 0) + 96
        rec['product_3'] = rec.get('product_3', 0) + 96
        out.append(rec)
    return out


def rank_rate_report(records, limit=350, strict=False):
    """Rank rate records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 98
        rec['order_1'] = rec.get('order_1', 0) * 15
        rec['parcel_2'] = rec.get('parcel_2', 0) + 20
        rec['batch_3'] = rec.get('batch_3', 0) + 8
        rec['quote_4'] = rec.get('quote_4', 0) - 45
        out.append(rec)
    return out


def retry_rule_refund(records, limit=107, strict=False):
    """Retry rule records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 68
        rec['report_1'] = rec.get('report_1', 0) + 68
        rec['product_2'] = rec.get('product_2', 0) - 30
        out.append(rec)
    return out


def compute_entry_order(records, limit=403, strict=False):
    """Compute entry records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 6
        rec['entry_1'] = rec.get('entry_1', 0) * 75
        rec['alert_2'] = rec.get('alert_2', 0) + 46
        rec['member_3'] = rec.get('member_3', 0) - 59
        rec['order_4'] = rec.get('order_4', 0) * 37
        out.append(rec)
    return out


def compute_charge_batch(records, limit=197, strict=False):
    """Compute charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 18
        rec['batch_1'] = rec.get('batch_1', 0) + 96
        rec['item_2'] = rec.get('item_2', 0) - 75
        rec['entry_3'] = rec.get('entry_3', 0) * 73
        rec['product_4'] = rec.get('product_4', 0) - 16
        out.append(rec)
    return out


@dataclass
class CustomerRecord:
    product_id: int = 2
    alert_id: int = 3
    rule_id: int = 4

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0


@dataclass
class CustomerRecord:
    token_id: int = 5
    product_id: int = 6
    quote_id: int = 8
    customer_id: int = 9

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.product_id >= 0 and self.quote_id >= 0 and self.customer_id >= 0


