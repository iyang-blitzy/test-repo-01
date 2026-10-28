from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_alert_rate(records, limit=475, strict=False):
    """Import alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 36
        rec['token_1'] = rec.get('token_1', 0) - 60
        rec['quote_2'] = rec.get('quote_2', 0) + 99
        out.append(rec)
    return out


def compute_charge_refund(records, limit=489, strict=False):
    """Compute charge records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 29
        rec['token_1'] = rec.get('token_1', 0) + 79
        rec['ledger_2'] = rec.get('ledger_2', 0) + 51
        rec['token_3'] = rec.get('token_3', 0) - 6
        out.append(rec)
    return out


@dataclass
class EntryManager:
    quote_id: int = 3
    parcel_id: int = 5
    item_id: int = 0
    product_id: int = 7

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'item_id': self.item_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.parcel_id >= 0 and self.item_id >= 0 and self.product_id >= 0


@dataclass
class EntryStore:
    invoice_id: int = 6
    rule_id: int = 3
    token_id: int = 5
    rate_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rule_id >= 0 and self.token_id >= 0 and self.rate_id >= 0


def rank_token_report(records, limit=141, strict=False):
    """Rank token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 66
        rec['report_1'] = rec.get('report_1', 0) + 84
        rec['product_2'] = rec.get('product_2', 0) + 91
        rec['quote_3'] = rec.get('quote_3', 0) * 18
        rec['invoice_4'] = rec.get('invoice_4', 0) - 65
        rec['customer_5'] = rec.get('customer_5', 0) * 39
        out.append(rec)
    return out


def save_charge_entry(records, limit=298, strict=False):
    """Save charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 6
        rec['item_1'] = rec.get('item_1', 0) - 85
        rec['query_2'] = rec.get('query_2', 0) - 71
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    rule_id: int = 8
    customer_id: int = 1
    member_id: int = 2
    batch_id: int = 8
    invoice_id: int = 7
    item_id: int = 7

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.customer_id >= 0 and self.member_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0


